"""Seed database with test data."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import create_app
from app.models import User, Place, Confirmation, BarrierReport, Route, UserLog
from app.extensions import db

def seed():
    app = create_app()
    
    with app.app_context():
        try:
            # Try to check if data exists
            exists = Place.query.first()
        except Exception:
            # If query fails (old schema), just create tables
            exists = None
        
        if exists:
            print("Data already exists. Clearing...")
            Route.query.delete()
            BarrierReport.query.delete()
            Confirmation.query.delete()
            Place.query.delete()
            User.query.delete()
            db.session.commit()
        
        # Create tables (safe to call multiple times)
        db.create_all()
        
        # Create test users
        admin = User(username='admin', email='admin@test.com')
        admin.set_password('admin123')
        admin.is_admin = True
        
        user1 = User(username='ivan', email='ivan@test.com')
        user1.set_password('ivan123')
        
        user2 = User(username='maria', email='maria@test.com')
        user2.set_password('maria123')
        
        db.session.add_all([admin, user1, user2])
        db.session.commit()
        
        print("Created users: admin, ivan, maria")
        
        # Create test places
        places_data = [
            {
                'name': 'City Polyclinic No.5',
                'address': 'ul. Lenina, 10',
                'lat': 55.7558,
                'lng': 37.6173,
                'category': 'medical',
                'description': 'Multi-profile polyclinic with accessible environment',
                'has_ramp': True,
                'has_elevator': True,
                'has_wide_doors': True,
                'has_accessible_toilet': True,
                'has_parking': True,
                'has_tactile_tiles': False,
                'created_by': admin.id
            },
            {
                'name': 'Central Library',
                'address': 'pr. Mira, 25',
                'lat': 55.7580,
                'lng': 37.6200,
                'category': 'culture',
                'description': 'Library with accessible entrance and elevator',
                'has_ramp': True,
                'has_elevator': True,
                'has_wide_doors': False,
                'has_accessible_toilet': True,
                'has_parking': False,
                'has_tactile_tiles': False,
                'created_by': user1.id
            },
            {
                'name': 'Mega Shopping Center',
                'address': 'ul. Gagarina, 50',
                'lat': 55.7600,
                'lng': 37.6150,
                'category': 'commerce',
                'description': 'Shopping center with full accessibility',
                'has_ramp': True,
                'has_elevator': True,
                'has_wide_doors': True,
                'has_accessible_toilet': True,
                'has_parking': True,
                'has_tactile_tiles': True,
                'created_by': user1.id
            },
            {
                'name': 'Moscow Railway Station',
                'address': 'pl. Vokzalnaya, 1',
                'lat': 55.7520,
                'lng': 37.6100,
                'category': 'transport',
                'description': 'Railway station',
                'has_ramp': True,
                'has_elevator': True,
                'has_wide_doors': True,
                'has_accessible_toilet': True,
                'has_parking': True,
                'has_tactile_tiles': True,
                'created_by': admin.id
            },
            {
                'name': 'Victory Park',
                'address': 'ul. Parkovaya, 5',
                'lat': 55.7620,
                'lng': 37.6250,
                'category': 'park',
                'description': 'Central park with accessible paths',
                'has_ramp': True,
                'has_elevator': False,
                'has_wide_doors': False,
                'has_accessible_toilet': False,
                'has_parking': True,
                'has_tactile_tiles': False,
                'created_by': user2.id
            },
            {
                'name': 'School No.15',
                'address': 'ul. Shkolnaya, 8',
                'lat': 55.7540,
                'lng': 37.6280,
                'category': 'education',
                'description': 'General education school',
                'has_ramp': False,
                'has_elevator': False,
                'has_wide_doors': False,
                'has_accessible_toilet': False,
                'has_parking': False,
                'has_tactile_tiles': False,
                'created_by': user2.id
            },
            {
                'name': 'Children Polyclinic',
                'address': 'ul. Zdorovya, 12',
                'lat': 55.7590,
                'lng': 37.6120,
                'category': 'medical',
                'description': 'Children polyclinic',
                'has_ramp': True,
                'has_elevator': False,
                'has_wide_doors': True,
                'has_accessible_toilet': True,
                'has_parking': False,
                'has_tactile_tiles': False,
                'created_by': admin.id
            },
            {
                'name': 'Art Museum',
                'address': 'pr. Kultury, 30',
                'lat': 55.7610,
                'lng': 37.6180,
                'category': 'culture',
                'description': 'Museum with accessible exhibition',
                'has_ramp': True,
                'has_elevator': True,
                'has_wide_doors': True,
                'has_accessible_toilet': True,
                'has_parking': True,
                'has_tactile_tiles': True,
                'created_by': user1.id
            },
        ]
        
        places = []
        for i, data in enumerate(places_data):
            # Первые 6 объектов approved, последние 2 pending
            if i < 6:
                data['status'] = 'approved'
            else:
                data['status'] = 'pending'
            
            place = Place(**data)
            db.session.add(place)
            places.append(place)
        
        db.session.commit()
        print(f"Created {len(places)} places")
        
        # Create confirmations
        confirmations_data = [
            (places[0].id, user1.id, True),
            (places[0].id, user2.id, True),
            (places[0].id, admin.id, True),
            (places[1].id, user1.id, True),
            (places[1].id, user2.id, False),
            (places[2].id, user1.id, True),
            (places[2].id, user2.id, True),
            (places[3].id, user1.id, True),
            (places[3].id, user2.id, True),
            (places[3].id, admin.id, True),
            (places[4].id, user1.id, True),
            (places[4].id, user2.id, False),
            (places[5].id, user1.id, False),
            (places[5].id, user2.id, False),
            (places[6].id, user1.id, True),
            (places[7].id, user1.id, True),
            (places[7].id, user2.id, True),
        ]
        
        for place_id, user_id, is_accessible in confirmations_data:
            confirmation = Confirmation(
                place_id=place_id,
                user_id=user_id,
                is_accessible=is_accessible
            )
            db.session.add(confirmation)
        
        db.session.commit()
        print(f"Created {len(confirmations_data)} confirmations")
        
        # Create barrier reports
        reports_data = [
            (places[5].id, user1.id, 'no_ramp', 'No ramp at entrance', 'new'),
            (places[5].id, user2.id, 'stairs', 'Only stairs, no elevator', 'new'),
            (places[0].id, user2.id, 'broken_elevator', 'Elevator broken', 'resolved'),
            (places[4].id, user1.id, 'no_parking', 'No accessible parking', 'new'),
        ]
        
        for place_id, user_id, category, description, status in reports_data:
            report = BarrierReport(
                place_id=place_id,
                user_id=user_id,
                category=category,
                description=description,
                status=status
            )
            db.session.add(report)
        
        db.session.commit()
        print(f"Created {len(reports_data)} reports")
        
        # Create test user logs
        logs_data = [
            (user1.id, 'place_created', '{"place_name": "City Polyclinic No.5"}', '127.0.0.1'),
            (user1.id, 'confirmation_added', '{"place_id": 1, "is_accessible": true}', '127.0.0.1'),
            (user1.id, 'report_created', '{"place_id": 5, "category": "no_ramp"}', '127.0.0.1'),
            (user2.id, 'place_created', '{"place_name": "Victory Park"}', '127.0.0.1'),
            (user2.id, 'confirmation_added', '{"place_id": 4, "is_accessible": false}', '127.0.0.1'),
            (admin.id, 'place_created', '{"place_name": "Moscow Railway Station"}', '127.0.0.1'),
            (admin.id, 'place_moderated', '{"place_id": 7, "action": "approve"}', '127.0.0.1'),
            (user1.id, 'route_built', '{"title": "Route to Park", "source": "valhalla"}', '127.0.0.1'),
        ]
        
        for user_id, action, details, ip in logs_data:
            log = UserLog(
                user_id=user_id,
                action=action,
                details=details,
                ip_address=ip
            )
            db.session.add(log)
        
        db.session.commit()
        print(f"Created {len(logs_data)} user logs")
        
        # Print summary
        print("\n=== DATABASE SUMMARY ===")
        print(f"Users: {User.query.count()}")
        print(f"Places: {Place.query.count()}")
        print(f"Confirmations: {Confirmation.query.count()}")
        print(f"Reports: {BarrierReport.query.count()}")
        print(f"Routes: {Route.query.count()}")
        print(f"User Logs: {UserLog.query.count()}")
        print("\nTest accounts:")
        print("  admin@test.com / admin123")
        print("  ivan@test.com / ivan123")
        print("  maria@test.com / maria123")

if __name__ == '__main__':
    seed()
