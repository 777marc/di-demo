from flask import Blueprint, current_app, jsonify

bp = Blueprint('main', __name__)


@bp.route('/health')
def health():
    return jsonify({'status': 'ok'})


@bp.route('/items')
def items():
    """Example route that uses the injected data service and logger.

    It resolves the container from `current_app.extensions['di_container']`.
    """
    container = current_app.extensions['di_container']
    # get instances from the container (providers are callables)
    logger = container.logger()
    data_service = container.data_service()

    logger.info('Handling /items request')
    items = data_service.get_items()
    return jsonify({'items': items})
