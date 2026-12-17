# Native Gazebo + RViz2 commissioning

Native Gazebo submerged vehicle with buoyancy and direct velocity control follows the energy-aware planner route. Energy remains a discrete cost proxy; no calibrated thrusters, hydrodynamic drag, current forces or battery model.

ROS 2 Jazzy, Gazebo Harmonic, live bridge, odometry and ground-truth pose, RViz2 markers and measured trajectories, actual desktop screen recording and ROS bag. Run `xvfb-run -a -s '-screen 0 1600x900x24' bash gazebo/run.sh`. Capture is verified separately from mission acceptance. [Workflow](https://github.com/panagiotagrosdouli/ABYSS/actions/workflows/native-demo.yml). Not physical robot validation.
