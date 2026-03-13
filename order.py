from flask import Flask,jsonify,request
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']="mysql+pymysql://root:root@localhost/ordered"
db=SQLAlchemy(app)
class order(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    cart_id=db.Column(db.Integer)
    user_id=db.Column(db.Integer)
    delivery_status=db.Column(db.String(50))
    payment_status=db.Column(db.String(50))
    delete_status=db.Column(db.Boolean)
    created_at=db.Column(db.DateTime,default=datetime.utcnow)
    updated_at=db.Column(db.DateTime,onupdate=datetime.utcnow)
    deleted_at=db.Column(db.DateTime,nullable=True)

    def to_dict(self):
        return{
            "cart_id":self.cart_id,
            "user_id":self.user_id,
            "payment_status":self.payment_status,
            "delete_status":self.delete_status,
            }
    
@app.route('/createorder',methods=["POST"])
def create_order():
    data=request.json
    new_order=order(cart_id=data["cart_id"],user_id=data["user_id"],
        payment_status=data.get("payment_status", "pending"),
        delivery_status=data.get("delivery_status", "pending"),
        delete_status=False)
    db.session.add(new_order)
    db.session.commit()

    return jsonify("order created successfully")

@app.route('/orderPayment/<int:id>', methods=['PUT'])
def payment_status(id):
    order = order.query.get(id)
    if not order:
        return jsonify({'error': 'Order not found'}), 404
    
    order.paymentStatus = 'paid'
    db.session.commit()

    return jsonify({'message': 'Payment status updated successfully'})

@app.route('/orderDelivery/<int:id>',methods=['PUT'])
def deliver_status(id):
    order = order.query.get(id)
    if not order:
        return jsonify({'error': 'Order not found'}), 404
    
    order.status = 'delivered'
    db.session.commit()

    return jsonify({'message': 'Delivery status updated successfully'})

@app.route('/getorderbyuser/<int:userId>', methods=['GET'])
def get_order(userId):
    orders = order.query.filter_by(userId=userId).all()
    order_list = []
    for order in orders:
        order_data = {
            'id': order.id,
            'cartId': order.cartId,
            'userId': order.userId,
            'paymentStatus': order.paymentStatus,
            'deleteStatus': order.deleteStatus,
            'createdAt': order.createdAt,
            'updatedAt': order.updatedAt,
            'deleteAt': order.deleteAt
        }
        order_list.append(order_data)
    
    return jsonify(order_list)


app.run()


       
        