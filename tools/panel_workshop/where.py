"""where things are: PANEL_WORK is a folder for pictures, sheets and drawing files (default ~/panel-work), PANEL_LISTS holds SYSTEM/gamelist.xml"""
import os,sys
REPO=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
W=os.environ.get('PANEL_WORK',os.path.expanduser('~/panel-work')).rstrip('/')+'/'
L=os.environ.get('PANEL_LISTS',W+'lists').rstrip('/')+'/'
sys.path[:0]=[REPO+'tools',REPO+'panel']
