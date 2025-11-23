import React, { useState } from 'react';
import AvailabilitySearch from './AvailabilitySearch';
import RoomList from './RoomList';
import BookingForm from './BookingForm';
import { apiClient } from '../api/client';
import '../style.css';

const App = ({ config }) => {
    const [step, setStep] = useState('search'); // search, select, book, confirmation
    const [searchParams, setSearchParams] = useState(null);
    const [rooms, setRooms] = useState([]);
    const [selectedRoom, setSelectedRoom] = useState(null);
    const [reservation, setReservation] = useState(null);
    const [error, setError] = useState(null);

    const handleSearch = async (params) => {
        setError(null);
        try {
            setSearchParams(params);
            // Use config.hotelId and config.roomTypeId if provided, or fallback to params
            const hotelId = config.hotelId || params.hotelId;
            const roomTypeId = config.roomTypeId || params.roomTypeId;

            const availableRooms = await apiClient.getAvailability(
                hotelId,
                roomTypeId,
                params.checkIn,
                params.checkOut
            );
            setRooms(availableRooms);
            setStep('select');
        } catch (err) {
            setError(err.message);
        }
    };

    const handleSelectRoom = (room) => {
        setSelectedRoom(room);
        setStep('book');
    };

    const handleBookingSubmit = async (guestData) => {
        setError(null);
        try {
            const res = await apiClient.createReservation({
                hotel_id: config.hotelId || searchParams.hotelId,
                room_type_id: config.roomTypeId || searchParams.roomTypeId, // In real app, room might have type info
                guest_name: guestData.name,
                check_in: searchParams.checkIn,
                check_out: searchParams.checkOut
            });
            setReservation(res);
            setStep('confirmation');
        } catch (err) {
            setError(err.message);
        }
    };

    return (
        <div className="hotel-widget">
            {error && <div className="error-msg">{error}</div>}

            {step === 'search' && (
                <AvailabilitySearch onSearch={handleSearch} />
            )}

            {step === 'select' && (
                <RoomList
                    rooms={rooms}
                    onSelect={handleSelectRoom}
                    onBack={() => setStep('search')}
                />
            )}

            {step === 'book' && (
                <BookingForm
                    room={selectedRoom}
                    searchParams={searchParams}
                    onSubmit={handleBookingSubmit}
                    onBack={() => setStep('select')}
                />
            )}

            {step === 'confirmation' && (
                <div className="widget-step">
                    <h3>Reservation Confirmed!</h3>
                    <p>ID: {reservation.id}</p>
                    <p>Guest: {reservation.guest_name}</p>
                    <p>Total: ${reservation.total_price}</p>
                    <button className="btn" onClick={() => setStep('search')}>New Booking</button>
                </div>
            )}
        </div>
    );
};

export default App;
