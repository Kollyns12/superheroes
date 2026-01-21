from flask import Blueprint, jsonify, request
from models import db, Hero, Power, HeroPower

api_bp = Blueprint('api', __name__)

# Health check
@api_bp.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'ok'}), 200


# GET /heroes
@api_bp.route('/heroes', methods=['GET'])
def get_heroes():
    heroes = Hero.query.all()
    return jsonify([hero.to_dict() for hero in heroes]), 200


# GET /heroes/:id
@api_bp.route('/heroes/<int:hero_id>', methods=['GET'])
def get_hero(hero_id):
    hero = Hero.query.get(hero_id)
    if not hero:
        return jsonify({'errors': ['Hero not found']}), 404
    return jsonify(hero.to_dict(rules=('include_hero_powers',))), 200


# GET /powers
@api_bp.route('/powers', methods=['GET'])
def get_powers():
    powers = Power.query.all()
    return jsonify([power.to_dict() for power in powers]), 200


# GET /powers/:id
@api_bp.route('/powers/<int:power_id>', methods=['GET'])
def get_power(power_id):
    power = Power.query.get(power_id)
    if not power:
        return jsonify({'errors': ['Power not found']}), 404
    return jsonify(power.to_dict()), 200


# PATCH /powers/:id
@api_bp.route('/powers/<int:power_id>', methods=['PATCH'])
def update_power(power_id):
    if not request.is_json:
        return jsonify({'errors': ['Request must be JSON']}), 400

    power = Power.query.get(power_id)
    if not power:
        return jsonify({'errors': ['Power not found']}), 404

    data = request.get_json() or {}

    try:
        if 'description' not in data:
            return jsonify({'errors': ['Description field required']}), 400

        power.description = data['description']
        db.session.commit()
        return jsonify(power.to_dict()), 200
    except ValueError as e:
        db.session.rollback()
        return jsonify({'errors': [str(e)]}), 400


# POST /hero_powers
@api_bp.route('/hero_powers', methods=['POST'])
def create_hero_power():
    if not request.is_json:
        return jsonify({'errors': ['Request must be JSON']}), 400

    data = request.get_json() or {}

    try:
        hero_power = HeroPower(
            hero_id=data.get('hero_id'),
            power_id=data.get('power_id'),
            strength=data.get('strength')
        )
        db.session.add(hero_power)
        db.session.commit()
        return jsonify(hero_power.to_dict()), 201
    except ValueError as e:
        db.session.rollback()
        return jsonify({'errors': [str(e)]}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({'errors': [str(e)]}), 400
