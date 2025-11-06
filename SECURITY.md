# Security Policy

## Supported Versions

We actively maintain and support the following versions with security updates:

| Version | Supported          |
| ------- | ------------------ |
| 1.x.x   | :white_check_mark: |

## Reporting a Vulnerability

We take the security of the CIA Threat Detection Framework seriously. If you discover a security vulnerability, please follow responsible disclosure practices.

### How to Report

**DO NOT** create a public GitHub issue for security vulnerabilities.

Instead, please report security issues via:

1. **Email**: security@[your-domain] (if applicable)
2. **GitHub Security Advisories**: Use the "Security" tab on our GitHub repository
3. **Private Disclosure**: Contact the maintainers directly

### What to Include

When reporting a vulnerability, please include:

- Description of the vulnerability
- Steps to reproduce the issue
- Potential impact assessment
- Suggested fix (if available)
- Your contact information for follow-up

### Response Timeline

- **Initial Response**: Within 48 hours of report
- **Status Update**: Within 7 days of initial response
- **Fix Timeline**: Varies based on severity
  - Critical: 1-7 days
  - High: 7-30 days
  - Medium: 30-90 days
  - Low: 90+ days or next release

### Disclosure Policy

- Security vulnerabilities will be disclosed publicly only after a fix is available
- We will credit researchers who responsibly disclose vulnerabilities (if desired)
- We follow coordinated disclosure timelines

## Security Best Practices

When using the CIA Threat Detection Framework:

1. **Keep Dependencies Updated**: Regularly update Python and all dependencies
2. **Use Virtual Environments**: Isolate the framework in a virtual environment
3. **Limit Access**: Restrict access to security monitoring systems
4. **Audit Logs**: Maintain comprehensive audit logs of all threat detections
5. **Secure Configuration**: Use `.env` files for sensitive configuration (never commit these)
6. **Review Code**: Audit any custom integrations or modifications
7. **Network Security**: Deploy in a secure network environment
8. **Credential Management**: Never hardcode credentials in code

## Known Security Considerations

### Stress Management Features

The box breathing and stress inoculation features are designed for security analysts. These should not be considered medical advice and do not replace professional mental health support.

### Training Data

The system uses simulated stress levels and threat scenarios for training. In production, ensure proper data handling and privacy policies are in place.

### Threat Classification

The tracking vs. targeting classification is based on indicators and heuristics. It should not be the sole basis for critical security decisions. Always combine with additional intelligence and human analysis.

## Security Updates

Security updates will be announced via:

- GitHub Security Advisories
- Release notes
- CHANGELOG.md

Subscribe to repository notifications to stay informed of security updates.

## Contact

For security-related inquiries that are not vulnerability reports:

- Open a discussion in the GitHub repository
- Contact the maintainers via GitHub

---

**Last Updated**: November 6, 2025
