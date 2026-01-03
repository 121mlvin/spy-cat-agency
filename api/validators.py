import requests
from rest_framework import serializers


def validate_cat_breed(breed):
    """
    Validate cat breed against TheCatAPI
    """
    try:
        response = requests.get(
            'https://api.thecatapi.com/v1/breeds',
            timeout=5
        )
        response.raise_for_status()

        breeds = response.json()
        valid_breeds = [b['name'].lower() for b in breeds]

        if breed.lower() not in valid_breeds:
            raise serializers.ValidationError(
                f"'{breed}' is not a valid cat breed. Please check TheCatAPI for valid breeds."
            )

    except requests.RequestException as e:
        raise serializers.ValidationError(
            f"Unable to validate breed: {str(e)}"
        )