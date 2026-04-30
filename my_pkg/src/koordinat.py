#!/usr/bin/env python
# -*- coding: utf-8 -*-

import rospy
import actionlib
from move_base_msgs.msg import MoveBaseAction, MoveBaseGoal

def move_to_goal(x, y, w):
    client = actionlib.SimpleActionClient('move_base', MoveBaseAction)
    
    client.wait_for_server()
    
    goal = MoveBaseGoal()
    goal.target_pose.header.frame_id = "map"
    goal.target_pose.header.stamp = rospy.Time.now()
    
    # Hedefin X ve Y koordinatları
    goal.target_pose.pose.position.x = x
    goal.target_pose.pose.position.y = y
    goal.target_pose.pose.orientation.w = w
    
    client.send_goal(goal)
    
    wait = client.wait_for_result()
    if not wait:
        rospy.logerr("Action sunucusu yanıt vermiyor!")
        rospy.signal_shutdown("Action sunucusu yanıt vermiyor!")
    else:
        return client.get_result()

if __name__ == '__main__':
    try:
        rospy.init_node('waypoint_navigator_node')
        
        # HEDEF KOORDİNATLAR
        waypoints = [
            (0.0, 1.5, 1.0),  # 1. Nokta
            (0.5, 0.5, 1.0),  # 2. Nokta
            (1.5, 0.0, 1.0),  # 3. Nokta
            (0.5, -0.5, 1.0), # 4. Nokta
            (-0.5, 0.0, 1.0)   # 5. Nokta (Başlangıca dönüş)
        ]
        
        for idx, point in enumerate(waypoints):
            rospy.loginfo("{}. Noktaya gidiliyor: X={}, Y={}".format(idx+1, point[0], point[1]))
            
            result = move_to_goal(point[0], point[1], point[2])
            
            if result:
                rospy.loginfo("{}. Noktaya başarıyla ulaşıldı!\n".format(idx+1))
                rospy.sleep(1) # Diğer hedefe geçmeden önce 1 saniye bekle
                
    except rospy.ROSInterruptException:
        rospy.loginfo("Navigasyon testi iptal edildi.")
