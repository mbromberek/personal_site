# -*- coding: utf-8 -*-

'''
BSD 3-Clause License
Copyright (c) 2021, Mike Bromberek
All rights reserved.
'''

# First Party Classes
from datetime import datetime, timedelta, date

# Third party classes
from flask import current_app

# Custom Classes
from app import db, login
from app import logger
from app.utils import nbrConv

class ComingUpTag(db.Model):
  __tablename__ = "tag"
  __table_args__ = {"schema": "comingup", "comment": "Tags for upcoming events."}
  id = db.Column(db.Integer, primary_key=True)
  user_id = db.Column(db.Integer, db.ForeignKey('fitness.user.id'))
  name = db.Column(db.String(255), index=True, nullable=False, unique=True)
  sort_order = db.Column(db.Integer())
  isrt_ts = db.Column(db.DateTime, nullable=False, index=True, default=datetime.utcnow)
  events = db.relationship('Event_tag', backref='event_tag', lazy='dynamic')
  
  def __init__(self, user_id, name, sortOrder):
    self.user_id = user_id
    self.name = name
    self.sortOrder = sortOrder
  
  def __repr__(self):
    return '<Tag {}: id {}>'.format( self.name, self.id)
  
  def from_dict(self, data, user_id):
    str_fields = ['name']
    
    setattr(self, 'user_id', user_id)
    if 'dateTime' in data:
      self.dateTime = datetime.strptime(data['dateTime'], '%Y-%m-%dT%H:%M:%SZ')
    for field in str_fields:
      if field in data:
          setattr(self, field, data[field])
    if 'sortOrder' in data:
      setattr(self, sort_order, nbrConv.to_int(data['sortOrder'], default=99))
    
  def to_dict(self):
    event_tag_lst = Event_tag.query.filter_by(user_id=self.user_id, event_id=self.id)
    event_tag_name_lst = [x.event_tag.name for x in event_tag_lst]
    event_dateTime_str = self.dateTime.isoformat(sep=' ') + 'Z'
    
    data = {
      'id': self.id,
      'user_id': self.user_id,
      'dateTime': event_dateTime_str,
      'name': self.name,
      'archived': 'Y' if self.archived else 'N',
      'isFullDay': 'Y' if self.isFullDay else 'N',
      'remainingUnit': self.remainingUnit,
      'eventTz': self.eventTz,
      'tags': event_tag_name_lst,
      'isrt_ts': self.isrt_ts.isoformat() + 'Z',
      '_links':{
          'self': url_for('api.get_event', id=self.id)
      }
    }
    return data
  

    
  @staticmethod
  def get_tag_id(tag_name):
      tag_rec = ComingUpTag.query.filter_by(name=tag_name).first()
      if tag_rec is None:
          return None
      return tag_rec.id

class Event_tag(db.Model):
      __table_args__ = {"schema": "comingup", 'comment':'Tags for grouping events. '}
      tag_id = db.Column(db.Integer, db.ForeignKey('comingup.tag.id'), primary_key=True, nullable=False)
      event_id = db.Column(db.Integer, db.ForeignKey('comingup.event.id'), primary_key=True, nullable=False)
      user_id = db.Column(db.Integer, db.ForeignKey('fitness.user.id'), nullable=False)
      isrt_ts = db.Column(db.DateTime, nullable=False, index=True, default=datetime.utcnow)
      
      def __repr__(self):
        return '<Event {} Tag {}>'.format( self.event_id, self.tag_id)
      
