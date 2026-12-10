
scenarios = [

    {
        "id": "TC001",
        "name": "Create Repair Order with valid details",
        "type": "positive",
        "test_data": {
            "email": "lavy@yopmail.com",
            "phone": "9599899387",
            "first_name": "Lavy",
            "last_name": "Test",
            "product": "Clothing",
            "category": "Coat",
            "style": "C0GFB",
            "signature": True
        },
        "expected_result": "Order should be created successfully"
    },

    {
        "id": "TC002",
        "name": "Create order with blank email",
        "type": "negative",
        "test_data": {
            "email": "",
        },
        "expected_result": "Email validation should appear"
    },

    {
        "id": "TC003",
        "name": "Create order with blank first name",
        "type": "negative",
        "test_data": {
            "first_name": "",
        },
        "expected_result": "First name validation should appear"
    },

    {
        "id": "TC004",
        "name": "Continue without signature",
        "type": "negative",
        "test_data": {
            "signature": False,
        },
        "expected_result": "Signature validation should appear"
    },

    {
        "id": "TC005",
        "name": "Create order with different product style",
        "type": "positive",
        "test_data": {
            "style": "C0GVB"
        },
        "expected_result": "Selected style should be saved correctly"
    }

]
