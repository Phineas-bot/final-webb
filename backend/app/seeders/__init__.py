"""Synthetic data seeder for YouthConnex GIS."""
import random
from datetime import datetime, timedelta
from faker import Faker
from sqlalchemy.orm import Session
from app.models import Opportunity, User, UserProfile
from app.core.security import get_password_hash
from app.database.session import SessionLocal, engine, Base

fake = Faker()

# Cameroon regions and major cities
CAMEROON_REGIONS = {
    "Adamawa": [
        {"city": "Ngaoundéré", "lat": 3.8667, "lng": 13.5833},
        {"city": "Garoua", "lat": 9.3077, "lng": 13.3947},
    ],
    "Centre": [
        {"city": "Yaoundé", "lat": 3.8667, "lng": 11.5167},
        {"city": "Soa", "lat": 3.6, "lng": 11.5},
    ],
    "East": [
        {"city": "Bertoua", "lat": 4.5953, "lng": 13.6708},
        {"city": "Batouri", "lat": 4.1597, "lng": 14.3697},
    ],
    "Far North": [
        {"city": "Maroua", "lat": 10.5904, "lng": 14.3158},
        {"city": "Garoua", "lat": 9.3077, "lng": 13.3947},
    ],
    "Littoral": [
        {"city": "Douala", "lat": 4.0511, "lng": 9.7679},
        {"city": "Edéa", "lat": 3.7667, "lng": 10.1333},
    ],
    "North": [
        {"city": "Garoua", "lat": 9.3077, "lng": 13.3947},
        {"city": "Poli", "lat": 8.6, "lng": 12.7},
    ],
    "Northwest": [
        {"city": "Bamenda", "lat": 5.9631, "lng": 10.1591},
        {"city": "Kumbo", "lat": 6.2, "lng": 10.3167},
    ],
    "West": [
        {"city": "Bafoussam", "lat": 5.7667, "lng": 10.4167},
        {"city": "Foumban", "lat": 5.75, "lng": 10.9167},
    ],
    "South": [
        {"city": "Ebolowa", "lat": 2.9167, "lng": 11.1667},
        {"city": "Kribi", "lat": 2.9333, "lng": 9.9},
    ],
    "Southwest": [
        {"city": "Buea", "lat": 4.1578, "lng": 9.2405},
        {"city": "Limbe", "lat": 4.0186, "lng": 9.2367},
    ],
}

# Opportunity templates
EMPLOYMENT_TITLES = [
    "Software Developer", "Sales Representative", "Finance Officer", "Marketing Manager",
    "Human Resources Specialist", "Project Manager", "Civil Engineer", "Accountant",
    "Data Analyst", "Business Consultant"
]

TRAINING_CENTERS = [
    "Software Development Bootcamp", "Digital Marketing Course", "Python Programming",
    "Web Design Fundamentals", "Mobile App Development", "Business Management",
    "Entrepreneurship Program", "Agricultural Technology"
]

ENTREPRENEURSHIP_HUBS = [
    "Tech Innovation Hub", "Business Incubator", "Creative Studio", "Startup Accelerator",
    "Digital Solutions Center", "Enterprise Development Center"
]

AGRICULTURAL_COOPERATIVES = [
    "Cocoa Farmers Cooperative", "Rice Growers Association", "Vegetable Farmers Network",
    "Coffee Producers Cooperative", "Plantain Farmers Group", "Livestock Farmers Union"
]

PUBLIC_PROJECTS = [
    "Road Rehabilitation Project", "Rural Electrification", "Water Supply Project",
    "School Infrastructure Development", "Healthcare Facility Expansion", "Bridge Construction"
]

SKILLS = [
    "Python", "JavaScript", "Java", "SQL", "Web Development", "Mobile Development",
    "Data Analysis", "Project Management", "Leadership", "Communication", "Problem Solving",
    "Agricultural Production", "Machine Operation", "Business Planning"
]

INTERESTS = [
    "employment", "training", "entrepreneurship", "agriculture", "public_project",
    "technology", "business", "development", "innovation"
]


def seed_opportunities(db: Session, num_opportunities: int = 2000):
    """Seed synthetic opportunities."""
    print(f"Seeding {num_opportunities} opportunities...")
    
    opportunities = []
    
    # Employment opportunities
    for _ in range(int(num_opportunities * 0.5)):
        region = random.choice(list(CAMEROON_REGIONS.keys()))
        city_data = random.choice(CAMEROON_REGIONS[region])
        
        opp = Opportunity(
            title=random.choice(EMPLOYMENT_TITLES),
            description=fake.paragraph(nb_sentences=5),
            category="employment",
            region=region,
            city=city_data["city"],
            address=fake.address(),
            latitude=city_data["lat"] + random.uniform(-0.5, 0.5),
            longitude=city_data["lng"] + random.uniform(-0.5, 0.5),
            contact_email=fake.email(),
            contact_phone=fake.phone_number(),
            contact_name=fake.name(),
            start_date=datetime.utcnow(),
            end_date=datetime.utcnow() + timedelta(days=random.randint(30, 180)),
            required_skills=", ".join(random.sample(SKILLS, k=random.randint(2, 5))),
            organization=fake.company(),
            salary_range=f"${random.randint(500, 3000)}-${random.randint(3000, 8000)}",
            location=f"POINT({city_data['lng'] + random.uniform(-0.5, 0.5)} {city_data['lat'] + random.uniform(-0.5, 0.5)})",
            is_active=True
        )
        opportunities.append(opp)
    
    # Training centers
    for _ in range(int(num_opportunities * 0.15)):
        region = random.choice(list(CAMEROON_REGIONS.keys()))
        city_data = random.choice(CAMEROON_REGIONS[region])
        
        opp = Opportunity(
            title=random.choice(TRAINING_CENTERS),
            description=fake.paragraph(nb_sentences=5),
            category="training",
            region=region,
            city=city_data["city"],
            address=fake.address(),
            latitude=city_data["lat"] + random.uniform(-0.5, 0.5),
            longitude=city_data["lng"] + random.uniform(-0.5, 0.5),
            contact_email=fake.email(),
            contact_phone=fake.phone_number(),
            contact_name=fake.name(),
            start_date=datetime.utcnow(),
            end_date=datetime.utcnow() + timedelta(days=random.randint(30, 365)),
            required_skills=", ".join(random.sample(SKILLS, k=random.randint(1, 3))),
            organization=fake.company(),
            salary_range=None,
            location=f"POINT({city_data['lng'] + random.uniform(-0.5, 0.5)} {city_data['lat'] + random.uniform(-0.5, 0.5)})",
            is_active=True
        )
        opportunities.append(opp)
    
    # Entrepreneurship hubs
    for _ in range(int(num_opportunities * 0.075)):
        region = random.choice(list(CAMEROON_REGIONS.keys()))
        city_data = random.choice(CAMEROON_REGIONS[region])
        
        opp = Opportunity(
            title=random.choice(ENTREPRENEURSHIP_HUBS),
            description=fake.paragraph(nb_sentences=5),
            category="entrepreneurship",
            region=region,
            city=city_data["city"],
            address=fake.address(),
            latitude=city_data["lat"] + random.uniform(-0.5, 0.5),
            longitude=city_data["lng"] + random.uniform(-0.5, 0.5),
            contact_email=fake.email(),
            contact_phone=fake.phone_number(),
            contact_name=fake.name(),
            start_date=datetime.utcnow(),
            end_date=None,
            required_skills=None,
            organization=fake.company(),
            salary_range=None,
            location=f"POINT({city_data['lng'] + random.uniform(-0.5, 0.5)} {city_data['lat'] + random.uniform(-0.5, 0.5)})",
            is_active=True
        )
        opportunities.append(opp)
    
    # Agricultural cooperatives
    for _ in range(int(num_opportunities * 0.15)):
        region = random.choice(list(CAMEROON_REGIONS.keys()))
        city_data = random.choice(CAMEROON_REGIONS[region])
        
        opp = Opportunity(
            title=random.choice(AGRICULTURAL_COOPERATIVES),
            description=fake.paragraph(nb_sentences=5),
            category="agriculture",
            region=region,
            city=city_data["city"],
            address=fake.address(),
            latitude=city_data["lat"] + random.uniform(-0.5, 0.5),
            longitude=city_data["lng"] + random.uniform(-0.5, 0.5),
            contact_email=fake.email(),
            contact_phone=fake.phone_number(),
            contact_name=fake.name(),
            start_date=datetime.utcnow(),
            end_date=None,
            required_skills="Agricultural knowledge, Farming experience",
            organization=fake.company(),
            salary_range=None,
            location=f"POINT({city_data['lng'] + random.uniform(-0.5, 0.5)} {city_data['lat'] + random.uniform(-0.5, 0.5)})",
            is_active=True
        )
        opportunities.append(opp)
    
    # Public projects
    for _ in range(int(num_opportunities * 0.125)):
        region = random.choice(list(CAMEROON_REGIONS.keys()))
        city_data = random.choice(CAMEROON_REGIONS[region])
        
        opp = Opportunity(
            title=random.choice(PUBLIC_PROJECTS),
            description=fake.paragraph(nb_sentences=5),
            category="public_project",
            region=region,
            city=city_data["city"],
            address=fake.address(),
            latitude=city_data["lat"] + random.uniform(-0.5, 0.5),
            longitude=city_data["lng"] + random.uniform(-0.5, 0.5),
            contact_email=fake.email(),
            contact_phone=fake.phone_number(),
            contact_name=fake.name(),
            start_date=datetime.utcnow(),
            end_date=datetime.utcnow() + timedelta(days=random.randint(90, 730)),
            required_skills=", ".join(random.sample(SKILLS, k=random.randint(1, 4))),
            organization="Government of Cameroon",
            salary_range=f"${random.randint(600, 5000)}-${random.randint(5000, 15000)}",
            location=f"POINT({city_data['lng'] + random.uniform(-0.5, 0.5)} {city_data['lat'] + random.uniform(-0.5, 0.5)})",
            is_active=True
        )
        opportunities.append(opp)
    
    db.add_all(opportunities)
    db.commit()
    print(f"✓ Seeded {len(opportunities)} opportunities")


def seed_users(db: Session, num_users: int = 50):
    """Seed synthetic users."""
    print(f"Seeding {num_users} test users...")
    
    # Create admin user
    admin_user = User(
        username="admin",
        email="admin@youthconnex.cm",
        hashed_password=get_password_hash("admin123"),
        full_name="YouthConnex Administrator",
        is_active=True,
        is_admin=True
    )
    db.add(admin_user)
    
    users = [admin_user]
    
    for i in range(num_users - 1):
        user = User(
            username=f"user{i}",
            email=f"user{i}@example.com",
            hashed_password=get_password_hash("password123"),
            full_name=fake.name(),
            bio=fake.sentence(nb_words=10),
            is_active=True,
            is_admin=False
        )
        db.add(user)
        users.append(user)
    
    db.commit()
    
    # Create user profiles
    print(f"Seeding user profiles...")
    for user in users:
        profile = UserProfile(
            user_id=user.id,
            education_level=random.choice(["Secondary", "Bachelor", "Master", "PhD"]),
            preferred_sectors=", ".join(random.sample(INTERESTS, k=random.randint(1, 3))),
            skills=", ".join(random.sample(SKILLS, k=random.randint(2, 5))),
            interests=", ".join(random.sample(INTERESTS, k=random.randint(2, 4))),
            preferred_region=random.choice(list(CAMEROON_REGIONS.keys())),
            preferred_distance_radius=random.choice([5, 10, 25, 50, 100])
        )
        db.add(profile)
    
    db.commit()
    print(f"✓ Seeded {len(users)} users with profiles")


def run_seeder():
    """Run the data seeder."""
    # Create database tables
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        # Check if data already exists
        opportunity_count = db.query(Opportunity).count()
        user_count = db.query(User).count()
        
        if opportunity_count == 0:
            seed_opportunities(db, num_opportunities=2000)
        else:
            print(f"ℹ Opportunities already seeded ({opportunity_count} records)")
        
        if user_count == 0:
            seed_users(db, num_users=50)
        else:
            print(f"ℹ Users already seeded ({user_count} records)")
        
        print("✓ Seeding completed successfully!")
    except Exception as e:
        print(f"✗ Error during seeding: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    run_seeder()
