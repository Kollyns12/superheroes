from app import db, create_app
from models import Hero, Power, HeroPower

app = create_app()

def seed_database():
    with app.app_context():
        try:
            # Clear existing data
            HeroPower.query.delete()
            Hero.query.delete()
            Power.query.delete()

            # Create powers
            powers_data = [
                {'name': 'super strength', 'description': 'gives the wielder super-human strengths'},
                {'name': 'flight', 'description': 'gives the wielder the ability to fly through the skies at supersonic speed'},
                {'name': 'super human senses', 'description': 'allows the wielder to use her senses at a super-human level'},
                {'name': 'elasticity', 'description': 'can stretch the human body to extreme lengths'}
            ]
            powers = [Power(**data) for data in powers_data]
            db.session.add_all(powers)
            db.session.commit()

            # Create heroes
            heroes_data = [
                {'name': 'Kamala Khan', 'super_name': 'Ms. Marvel'},
                {'name': 'Doreen Green', 'super_name': 'Squirrel Girl'},
                {'name': 'Gwen Stacy', 'super_name': 'Spider-Gwen'},
                {'name': 'Janet Van Dyne', 'super_name': 'The Wasp'},
                {'name': 'Wanda Maximoff', 'super_name': 'Scarlet Witch'},
                {'name': 'Carol Danvers', 'super_name': 'Captain Marvel'},
                {'name': 'Jean Grey', 'super_name': 'Dark Phoenix'},
                {'name': 'Ororo Munroe', 'super_name': 'Storm'},
                {'name': 'Kitty Pryde', 'super_name': 'Shadowcat'},
                {'name': 'Elektra Natchios', 'super_name': 'Elektra'}
            ]
            heroes = [Hero(**data) for data in heroes_data]
            db.session.add_all(heroes)
            db.session.commit()

            # Create hero powers (linking by objects instead of IDs)
            hero_powers_data = [
                {'hero': heroes[0], 'power': powers[0], 'strength': 'Strong'},
                {'hero': heroes[0], 'power': powers[1], 'strength': 'Average'},
                {'hero': heroes[1], 'power': powers[2], 'strength': 'Average'},
                {'hero': heroes[2], 'power': powers[0], 'strength': 'Strong'},
                {'hero': heroes[2], 'power': powers[2], 'strength': 'Weak'},
                {'hero': heroes[3], 'power': powers[1], 'strength': 'Strong'},
                {'hero': heroes[4], 'power': powers[0], 'strength': 'Average'},
                {'hero': heroes[5], 'power': powers[1], 'strength': 'Strong'},
                {'hero': heroes[6], 'power': powers[0], 'strength': 'Strong'},
                {'hero': heroes[7], 'power': powers[1], 'strength': 'Strong'},
                {'hero': heroes[8], 'power': powers[2], 'strength': 'Average'},
                {'hero': heroes[9], 'power': powers[0], 'strength': 'Weak'},
            ]
            hero_powers = [HeroPower(**data) for data in hero_powers_data]
            db.session.add_all(hero_powers)
            db.session.commit()

            print("✅ Database seeded successfully!")
        except Exception as e:
            db.session.rollback()
            print(f" Error seeding database: {e}")


if __name__ == '__main__':
    seed_database()
