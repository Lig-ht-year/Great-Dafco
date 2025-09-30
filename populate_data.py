#!/usr/bin/env python
"""
Script to populate SchoolData model with required data from BACKEND_HANDOVER.md
"""
import os
import sys
import django
from pathlib import Path

# Add the Backend directory to Python path
sys.path.append(str(Path.cwd() / 'Backend'))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'great_dafco.settings')

try:
    django.setup()
    print('Django setup successful')

    from core.models import SchoolData
    print(f'SchoolData model exists, current count: {SchoolData.objects.count()}')

    # Data to populate based on BACKEND_HANDOVER.md
    school_data = [
        {
            'data_type': 'requirements',
            'data_content': {
                'requirements': [
                    'Completed BECE (Basic Education Certificate Examination)',
                    'Minimum age of 15 years',
                    'Completed application form',
                    'Valid birth certificate',
                    'Passport photograph'
                ]
            }
        },
        {
            'data_type': 'process',
            'data_content': {
                'steps': [
                    'Complete the online application form',
                    'Submit required documents',
                    'Pay application fee',
                    'Attend interview (if required)',
                    'Receive admission letter'
                ]
            }
        },
        {
            'data_type': 'dates',
            'data_content': {
                'dates': [
                    {
                        'title': 'Application Opens',
                        'date': 'January 15, 2024'
                    },
                    {
                        'title': 'Application Deadline',
                        'date': 'March 31, 2024'
                    },
                    {
                        'title': 'Interview Period',
                        'date': 'April 1-15, 2024'
                    }
                ]
            }
        },
        {
            'data_type': 'contacts',
            'data_content': {
                'contacts': [
                    {
                        'type': 'director',
                        'icon': '👨‍💼',
                        'title': 'Director',
                        'name': 'John Owusu Ogbordjor',
                        'email': 'Ogbojohn@gmail.com',
                        'phone': '0243537124',
                        'description': 'For general school administration and leadership matters'
                    },
                    {
                        'type': 'academic',
                        'icon': '🎓',
                        'title': 'Academic Office',
                        'name': 'Academic Team',
                        'email': 'greatdafwaca25@gmail.com',
                        'phone': '0249183565',
                        'phone2': '0501326757',
                        'description': 'For academic programs, curriculum, and student academic support'
                    },
                    {
                        'type': 'admission',
                        'icon': '📝',
                        'title': 'Admission Office',
                        'name': 'Admission Team',
                        'email': 'gdafwshs@gmail.com',
                        'phone': '0548357042',
                        'description': 'For admission inquiries, applications, and enrollment information'
                    }
                ]
            }
        },
        {
            'data_type': 'visiting-hours',
            'data_content': {
                'hours': [
                    {
                        'day': 'Monday - Friday',
                        'time': '8:00 AM - 4:00 PM'
                    },
                    {
                        'day': 'Saturday',
                        'time': '9:00 AM - 12:00 PM'
                    },
                    {
                        'day': 'Sunday',
                        'time': 'Closed'
                    }
                ]
            }
        },
        {
            'data_type': 'quick-contact',
            'data_content': {
                'quickContacts': [
                    {
                        'icon': '📞',
                        'title': 'Call Us',
                        'description': '0548357042',
                        'link': 'tel:0548357042'
                    },
                    {
                        'icon': '✉️',
                        'title': 'Email Us',
                        'description': 'gdafwshs@gmail.com',
                        'link': 'mailto:gdafwshs@gmail.com'
                    }
                ]
            }
        },
        {
            'data_type': 'footer-contact',
            'data_content': {
                'footerContact': {
                    'email': 'gdafwshs@gmail.com',
                    'phone': '0548357042',
                    'director': '0243537124',
                    'address': 'Donyina, Ejisu Municipal, Kumasi, Ghana'
                }
            }
        }
    ]

    # Create or update records
    for data_item in school_data:
        obj, created = SchoolData.objects.update_or_create(
            data_type=data_item['data_type'],
            defaults={'data_content': data_item['data_content']}
        )
        print(f'{"Created" if created else "Updated"}: {obj.data_type}')

    print(f'Total SchoolData records: {SchoolData.objects.count()}')

except Exception as e:
    print(f'Error: {e}')
    import traceback
    traceback.print_exc()
