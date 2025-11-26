#!/usr/bin/env python
"""
Script de monitoring pour vérifier la santé de l'application INTIA ASSURANCE.
À exécuter via cron toutes les minutes ou via un service de monitoring externe.

Usage:
    python monitor_health.py [--url URL] [--timeout TIMEOUT] [--verbose]

Exemples:
    python monitor_health.py
    python monitor_health.py --url https://intia-assurance.com/api/health/
    python monitor_health.py --timeout 5 --verbose
"""
import argparse
import requests
import sys
import json
from datetime import datetime
from typing import Dict, Optional


class HealthMonitor:
    """Classe pour monitorer la santé de l'application."""
    
    def __init__(self, base_url: str, timeout: int = 10):
        """
        Initialise le monitor.
        
        Args:
            base_url: URL de base de l'application (ex: https://intia-assurance.com)
            timeout: Timeout en secondes pour les requêtes
        """
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.endpoints = {
            'basic': f'{self.base_url}/api/health/',
            'db': f'{self.base_url}/api/health/db/',
            'cache': f'{self.base_url}/api/health/cache/',
            'full': f'{self.base_url}/api/health/full/',
        }
    
    def check_endpoint(self, endpoint_name: str, endpoint_url: str) -> Dict:
        """
        Vérifie un endpoint spécifique.
        
        Args:
            endpoint_name: Nom de l'endpoint (pour logging)
            endpoint_url: URL complète de l'endpoint
            
        Returns:
            Dictionnaire avec les résultats du check
        """
        result = {
            'endpoint': endpoint_name,
            'url': endpoint_url,
            'status': 'unknown',
            'response_time': None,
            'http_status': None,
            'error': None,
            'timestamp': datetime.now().isoformat(),
        }
        
        try:
            start_time = datetime.now()
            response = requests.get(endpoint_url, timeout=self.timeout)
            response_time = (datetime.now() - start_time).total_seconds()
            
            result['response_time'] = response_time
            result['http_status'] = response.status_code
            
            if response.status_code == 200:
                try:
                    data = response.json()
                    if data.get('status') == 'healthy':
                        result['status'] = 'healthy'
                    else:
                        result['status'] = 'unhealthy'
                        result['error'] = f"Status: {data.get('status')}"
                except json.JSONDecodeError:
                    result['status'] = 'error'
                    result['error'] = 'Invalid JSON response'
            else:
                result['status'] = 'error'
                result['error'] = f'HTTP {response.status_code}'
                
        except requests.exceptions.Timeout:
            result['status'] = 'timeout'
            result['error'] = f'Request timeout (> {self.timeout}s)'
        except requests.exceptions.ConnectionError:
            result['status'] = 'connection_error'
            result['error'] = 'Connection refused - Service unavailable'
        except requests.exceptions.RequestException as e:
            result['status'] = 'error'
            result['error'] = str(e)
        except Exception as e:
            result['status'] = 'error'
            result['error'] = f'Unexpected error: {str(e)}'
        
        return result
    
    def check_all(self, verbose: bool = False) -> Dict:
        """
        Vérifie tous les endpoints de health check.
        
        Args:
            verbose: Afficher les détails
            
        Returns:
            Dictionnaire avec les résultats de tous les checks
        """
        results = {
            'timestamp': datetime.now().isoformat(),
            'base_url': self.base_url,
            'checks': {},
            'overall_status': 'unknown',
        }
        
        # Vérifier l'endpoint basique d'abord
        basic_result = self.check_endpoint('basic', self.endpoints['basic'])
        results['checks']['basic'] = basic_result
        
        if verbose:
            self._print_result(basic_result)
        
        # Si le basic check échoue, ne pas continuer
        if basic_result['status'] != 'healthy':
            results['overall_status'] = 'unhealthy'
            return results
        
        # Vérifier les autres endpoints
        for name, url in self.endpoints.items():
            if name != 'basic':
                result = self.check_endpoint(name, url)
                results['checks'][name] = result
                if verbose:
                    self._print_result(result)
        
        # Déterminer le statut global
        all_healthy = all(
            check['status'] == 'healthy' 
            for check in results['checks'].values()
        )
        results['overall_status'] = 'healthy' if all_healthy else 'unhealthy'
        
        return results
    
    def _print_result(self, result: Dict):
        """Affiche le résultat d'un check."""
        status_icon = {
            'healthy': '✓',
            'unhealthy': '✗',
            'error': '✗',
            'timeout': '⏱',
            'connection_error': '🔌',
        }.get(result['status'], '?')
        
        print(f"{status_icon} {result['endpoint']:10} | "
              f"Status: {result['status']:15} | "
              f"HTTP: {result['http_status'] or 'N/A':3} | "
              f"Time: {result['response_time']:.3f}s" if result['response_time'] else f"Time: N/A")
        
        if result['error']:
            print(f"    Error: {result['error']}")


def main():
    """Fonction principale."""
    parser = argparse.ArgumentParser(
        description='Monitor the health of INTIA ASSURANCE application'
    )
    parser.add_argument(
        '--url',
        default='http://127.0.0.1:8000',
        help='Base URL of the application (default: http://127.0.0.1:8000)'
    )
    parser.add_argument(
        '--timeout',
        type=int,
        default=10,
        help='Request timeout in seconds (default: 10)'
    )
    parser.add_argument(
        '--verbose',
        '-v',
        action='store_true',
        help='Verbose output'
    )
    parser.add_argument(
        '--json',
        action='store_true',
        help='Output results as JSON'
    )
    
    args = parser.parse_args()
    
    # Créer le monitor
    monitor = HealthMonitor(args.url, args.timeout)
    
    # Exécuter les checks
    results = monitor.check_all(verbose=args.verbose)
    
    # Afficher les résultats
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print(f"\n{'='*60}")
        print(f"Health Check Summary - {results['timestamp']}")
        print(f"{'='*60}")
        print(f"Base URL: {results['base_url']}")
        print(f"Overall Status: {results['overall_status'].upper()}")
        print(f"{'='*60}\n")
    
    # Code de sortie
    exit_code = 0 if results['overall_status'] == 'healthy' else 1
    sys.exit(exit_code)


if __name__ == '__main__':
    main()

