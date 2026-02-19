"""DNS lookup and IP resolution utilities."""

import socket
from typing import Optional, List, Tuple


class DNSLookup:
    """Handles DNS resolution and IP lookups."""

    @staticmethod
    def resolve_hostname(hostname: str) -> Optional[str]:
        """Resolve hostname to IPv4 address.
        
        Args:
            hostname: Domain name to resolve
            
        Returns:
            IPv4 address or None if resolution fails
        """
        try:
            ip = socket.gethostbyname(hostname)
            return ip
        except socket.gaierror:
            return None

    @staticmethod
    def resolve_hostname_all(hostname: str) -> List[str]:
        """Resolve hostname to all IPv4 addresses.
        
        Args:
            hostname: Domain name to resolve
            
        Returns:
            List of IPv4 addresses
        """
        try:
            result = socket.getaddrinfo(hostname, None, socket.AF_INET)
            return list(set([addr[4][0] for addr in result]))
        except socket.gaierror:
            return []

    @staticmethod
    def reverse_lookup(ip: str) -> Optional[str]:
        """Reverse DNS lookup.
        
        Args:
            ip: IP address to lookup
            
        Returns:
            Hostname or None if lookup fails
        """
        try:
            hostname, _, _ = socket.gethostbyaddr(ip)
            return hostname
        except socket.herror:
            return None

    @staticmethod
    def is_valid_ip(ip: str) -> bool:
        """Check if string is valid IPv4 address."""
        try:
            socket.inet_aton(ip)
            return True
        except socket.error:
            return False
