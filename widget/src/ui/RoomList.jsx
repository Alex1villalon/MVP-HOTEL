import React from 'react';

const RoomList = ({ rooms, onSelect, onBack }) => {
    if (rooms.length === 0) {
        return (
            <div className="widget-step">
                <p>No rooms available for these dates.</p>
                <button className="btn" onClick={onBack}>Back</button>
            </div>
        );
    }

    return (
        <div className="widget-step">
            <h3>Select a Room</h3>
            {rooms.map(room => (
                <div key={room.id} className="room-card">
                    <h4>Room {room.number}</h4>
                    <button className="btn" onClick={() => onSelect(room)}>Select</button>
                </div>
            ))}
            <button className="btn" style={{ marginTop: '10px', backgroundColor: '#6c757d' }} onClick={onBack}>Back</button>
        </div>
    );
};

export default RoomList;
