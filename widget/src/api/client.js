const API_BASE_URL = 'http://localhost:8000/api/v1';

export class ApiClient {
    constructor(baseUrl = API_BASE_URL) {
        this.baseUrl = baseUrl;
    }

    async getAvailability(hotelId, roomTypeId, checkIn, checkOut) {
        const params = new URLSearchParams({
            hotel_id: hotelId,
            room_type_id: roomTypeId,
            check_in: checkIn,
            check_out: checkOut,
        });

        const response = await fetch(`${this.baseUrl}/availability/?${params}`);
        if (!response.ok) {
            throw new Error('Failed to fetch availability');
        }
        return response.json();
    }

    async getPricingQuote(hotelId, roomTypeId, checkIn, checkOut) {
        const response = await fetch(`${this.baseUrl}/pricing/quote`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                hotel_id: hotelId,
                room_type_id: roomTypeId,
                check_in: checkIn,
                check_out: checkOut,
            }),
        });

        if (!response.ok) {
            throw new Error('Failed to fetch pricing quote');
        }
        return response.json();
    }

    async createReservation(reservationData) {
        const response = await fetch(`${this.baseUrl}/reservations/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(reservationData),
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || 'Failed to create reservation');
        }
        return response.json();
    }
}

export const apiClient = new ApiClient();
