# -*- coding: utf-8 -*-

'''
BSD 3-Clause License
Copyright (c) 2021, Mike Bromberek
All rights reserved.
'''

# First party classes
import os, glob, shutil
from datetime import datetime, timedelta, date
import json

# 3rd Party classes
from flask import jsonify, request, url_for, abort, current_app, send_from_directory
from werkzeug.utils import secure_filename

# Custom Classes
from app import db
from app.model.comingup.event import Event
from app.model.comingup.tag import ComingUpTag, Event_tag
from app.api import bp
from app.api.auth import token_auth
from app.api.errors import bad_request
from app import logger
from app.utils import dt_conv

@bp.route('/replaceevents', methods=['POST'])
@token_auth.login_required
def replaceEvents():
  logger.info('replace_events')
  user_id = token_auth.current_user().id
  logger.info('User ID: ' + str(user_id))
  # dataLst = request.get_json() or [{}]
  logger.info(request.files)
  if 'file' not in request.files:
    logger.info('no file')
    return jsonify("No file found"), 400
  logger.info(str(request.files['file']))
  uploaded_file = request.files['file']
  fname = secure_filename(uploaded_file.filename)
  
  tempDir = os.path.join(current_app.config['WRKT_FILE_DIR'], str(user_id), 'temp')
  workDir = os.path.join(current_app.config['WRKT_FILE_DIR'], str(user_id), 'work')
  
  if not os.path.exists(workDir):
    os.makedirs(os.path.join(workDir))
  else:
    # TODO: should I remove this and just ensure files from this function get removed?
    # fao.clean_dir(workDir)
    logger.info('should clean directorty')

  if file_ext = '.json':
    # Process json file
    # store new events and tags in own lists
    # delete contents of event and tag tables
    # store new events, tags and event_tag in tables and event_tag table
    
  else:
    logger.info('No file to process')
    clean_dir(workDir)
    clean_dir(tempDir)
    return jsonify("No valid files to process"), 400
