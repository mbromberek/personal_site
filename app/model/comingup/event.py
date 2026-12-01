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

class Event(db.Model):
  __table_args__ = {"schema": "comingup", "comment": "Tags for upcoming events."}
  id = db.Column(db.Integer, primary_key=True)
  user_id = db.Column(db.Integer, db.ForeignKey('fitness.user.id'))
  dateTime = db.Column(db.DateTime, index=True, nullable=False)
  name = db.Column(db.String(255), index=True, nullable=False, unique=True)
  archived = db.Column(db.Boolean())
  eventTz = db.Column(db.String(255))
  remaining_unit = db.Column(db.String(255))
  is_full_day = db.Column(db.Boolean())
  
  isrt_ts = db.Column(db.DateTime, nullable=False, index=True, default=datetime.utcnow)
  tags = db.relationship('Event_tag', backref='event_tag', lazy='dynamic')

  def from_dict(self, data, user_id):    
    setattr(self, 'user_id', user_id)
    if 'dateTime' in data:
      self.dateTime = datetime.strptime(data['dateTime'], '%Y-%m-%dT%H:%M:%SZ')

    if 'name' in data:
      self.name = data['name']
    if 'eventTz' in data:
      self.eventTz = data['eventTz']
    if 'remainingUnit' in data:
      self.remaining_unit = data['remainingUnit']
    
    if 'archived' in data:
      self.archived = True if data['archived'] == 'Y' else False
    if 'isFullDay' in data:
      self.is_full_day = True if data['isFullDay'] == 'Y' else False
    
  def to_dict(self):
    event_tag_lst = Event_tag.query.filter_by(user_id=self.user_id, event_id=self.id)
    event_tag_name_lst = [x.event_tag.name for x in event_tag_lst]
    event_dateTime_str = self.dateTime.isoformat(sep=' ') + 'Z'
    
    data = {
      'id': self.id,
      'user_id': self.user_id,
      'wrkt_dttm': wrkt_dttm_str,
      'name': self.name,
      'archived': 'Y' if self.archived else 'N',
      'isFullDay': 'Y' if self.is_full_day else 'N',
      'remainingUnit': self.remaining_unit,
      'eventTz': self.eventTz,
      'tags': event_tag_name_lst,
      'isrt_ts': self.isrt_ts.isoformat() + 'Z',
      '_links':{
          'self': url_for('api.get_event', id=self.id)
      }
    }
    return data
  


