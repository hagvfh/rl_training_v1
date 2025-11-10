# Copyright (c) 2025 Deep Robotics
# SPDX-License-Identifier: BSD 3-Clause

# Copyright (c) 2024-2025 Ziqi Fan
# SPDX-License-Identifier: Apache-2.0

import torch

from isaaclab.managers import SceneEntityCfg, TerminationTermCfg as DoneTerm
from isaaclab.utils import configclass

from rl_training.tasks.manager_based.locomotion.velocity.velocity_env_cfg import LocomotionVelocityRoughEnvCfg
# from isaaclab.sensors.ray_caster import GridPatternCfg
##
# Pre-defined configs
##
from rl_training.assets.deeprobotics import DEEPROBOTICS_LITE3_CFG  # isort: skip


@configclass
class DeeproboticsLite3RoughEnvCfg(LocomotionVelocityRoughEnvCfg):
    base_link_name = "TORSO"
    # foot_link_name = ".*_FOOT"
    foot_link_name = [
        "FL_FOOT",
        "FR_FOOT",
        "HL_FOOT",
        "HR_FOOT",
    ]
    # fmt: off
    joint_names = [
        "FL_HipX_joint", "FL_HipY_joint", "FL_Knee_joint",
        "FR_HipX_joint", "FR_HipY_joint", "FR_Knee_joint",
        "HL_HipX_joint", "HL_HipY_joint", "HL_Knee_joint",
        "HR_HipX_joint", "HR_HipY_joint", "HR_Knee_joint",
    ]

    link_names = [
       'TORSO', 
       'FL_HIP', 'FR_HIP', 'HL_HIP', 'HR_HIP', 
       'FL_THIGH', 'FR_THIGH', 'HL_THIGH', 'HR_THIGH', 
       'FL_SHANK', 'FR_SHANK', 'HL_SHANK', 'HR_SHANK', 
    ]
    undesired_names = [
       'TORSO', 
       'FL_HIP', 'FR_HIP', 'HL_HIP', 'HR_HIP', 
       'FL_THIGH', 'FR_THIGH', 'HL_THIGH', 'HR_THIGH', 
    ]
    # fmt: on

    def __post_init__(self):
        # post init of parent
        super().__post_init__()

        # ------------------------------Sence------------------------------
        self.scene.robot = DEEPROBOTICS_LITE3_CFG.replace(prim_path="{ENV_REGEX_NS}/Robot")
        self.scene.height_scanner.prim_path = "{ENV_REGEX_NS}/Robot/" + self.base_link_name
        self.scene.height_scanner_base.prim_path = "{ENV_REGEX_NS}/Robot/" + self.base_link_name
        self.scene.height_scanner.pattern_cfg.resolution = 0.07 #  = GridPatternCfg(resolution=0.07, size=[1.6, 1.0]),

        # ------------------------------Observations------------------------------
        self.observations.policy.base_lin_vel = None # type: ignore
        self.observations.policy.height_scan = None # type: ignore
        self.observations.policy.base_ang_vel.scale = 0.25
        self.observations.policy.joint_pos.scale = 1.0
        self.observations.policy.joint_vel.scale = 0.05
        self.observations.policy.joint_pos.params["asset_cfg"].joint_names = self.joint_names
        self.observations.policy.joint_vel.params["asset_cfg"].joint_names = self.joint_names

        self.observations.critic.base_lin_vel.scale = 2.0
        self.observations.critic.height_scan.scale = 6.0


        # ------------------------------Actions------------------------------
        # reduce action scale
        self.actions.joint_pos.scale = {".*_HipX_joint": 0.125, "^(?!.*_HipX_joint).*": 0.25}
        self.actions.joint_pos.clip = {".*": (-100.0, 100.0)}
        self.actions.joint_pos.joint_names = self.joint_names

        # ------------------------------Events------------------------------
        self.events.randomize_reset_base.params = {
            "pose_range": {
                "x": (-1.0, 1.0),
                "y": (-1.0, 1.0),
                "z": (0.0, 0.0),
                "roll": (-0.3, 0.3),
                "pitch": (-0.3, 0.3),
                "yaw": (-3.14, 3.14),
            },
            "velocity_range": {
                "x": (-0.2, 0.2),
                "y": (-0.2, 0.2),
                "z": (-0.2, 0.2),
                "roll": (-0.05, 0.05),
                "pitch": (-0.05, 0.05),
                "yaw": (-0.0, 0.0),
            },
        }

        self.events.randomize_rigid_body_material.params["static_friction_range"] = (0.6, 1.2)
        self.events.randomize_rigid_body_material.params["dynamic_friction_range"] = (0.5, 1.0)
        self.events.randomize_rigid_body_material.params["restitution_range"] = (0.0, 0.005)
        self.events.randomize_rigid_body_material.params["num_buckets"] = 256    


        self.events.randomize_reset_base.params = {
            "pose_range": {"x": (-0.5, 0.5), "y": (-0.5, 0.5), "yaw": (-3.14, 3.14)},
            "velocity_range": {
                "x": (0.0, 0.0),
                "y": (0.0, 0.0),
                "z": (0.0, 0.0),
                "roll": (0.0, 0.0),
                "pitch": (0.0, 0.0),
                "yaw": (0.0, 0.0),
            },
        }


    
        self.events.randomize_rigid_body_mass.params["asset_cfg"].body_names = self.base_link_name # [self.base_link_name]
        self.events.randomize_rigid_body_mass.params["mass_distribution_params"] = (-1.0, 1.0)


        self.events.randomize_com_positions.params["asset_cfg"].body_names = self.base_link_name # [self.base_link_name]
        self.events.randomize_com_positions.params["com_range"] = {
            "x": (-0.03, 0.03),
            "y": (-0.03, 0.03),
            "z": (-0.01, 0.01),
        }  

        # self.events.randomize_com_positions = None

        self.events.randomize_apply_external_force_torque.params["asset_cfg"].body_names = [".*TORSO.*"]  


        # self.events.randomize_push_robot = None
        self.events.randomize_push_robot.params["velocity_range"] = {
            "x": (-0.4, 0.4),
            "y": (-0.4, 0.4),
        }   

    
        # self.events.randomize_actuator_gains.params["asset_cfg"].joint_names = self.joint_names
        self.events.randomize_actuator_gains.params = {
            "asset_cfg": SceneEntityCfg("robot", joint_names=".*"),
            "stiffness_distribution_params": (0.8, 1.2),
            "damping_distribution_params": (0.8, 1.3),
            "operation": "scale",
            "distribution": "uniform",
        }




        # # scale down the terrains because the robot is small
        # self.scene.terrain.terrain_generator.sub_terrains["boxes"].grid_height_range = (0.025, 0.1)
        # self.scene.terrain.terrain_generator.soffsetub_terrains["random_rough"].noise_range = (0.01, 0.06)
        # self.scene.terrain.terrain_generator.sub_terrains["random_rough"].noise_step = 0.01

        # ------------------------------Rewards------------------------------
        self.rewards.action_rate_l2.weight = -0.02
        # self.rewards.smoothness_2.weight = -0.0075

        self.rewards.base_height_l2.weight = -1.0
        self.rewards.base_height_l2.params["target_height"] = 0.35
        self.rewards.base_height_l2.params["asset_cfg"].body_names = [self.base_link_name]

        self.rewards.feet_air_time.weight = 0.2
        self.rewards.feet_air_time.params["threshold"] = 0.5
        self.rewards.feet_air_time.params["sensor_cfg"].body_names = self.foot_link_name
        # self.rewards.feet_air_time_variance.weight = -2.0
        # self.rewards.feet_air_time_variance.params["sensor_cfg"].body_names = [self.foot_link_name]

        self.rewards.feet_stumble.weight = -1.0  
        self.rewards.feet_stumble.params["sensor_cfg"].body_names = self.foot_link_name  

        self.rewards.feet_slide.weight = -0.05
        self.rewards.feet_slide.params["sensor_cfg"].body_names = self.foot_link_name
        self.rewards.feet_slide.params["asset_cfg"].body_names = self.foot_link_name
        self.rewards.stand_still.weight = -0.5
        self.rewards.stand_still.params["asset_cfg"].joint_names = self.joint_names
        self.rewards.stand_still.params["command_threshold"] = 0.1
        self.rewards.feet_height_body.weight = -1.5
        self.rewards.feet_height_body.params["target_height"] = -0.20
        self.rewards.feet_height_body.params["asset_cfg"].body_names = self.foot_link_name
        self.rewards.feet_height.weight = -0.2
        self.rewards.feet_height.params["asset_cfg"].body_names = self.foot_link_name
        self.rewards.feet_height.params["target_height"] = 0.14
        self.rewards.contact_forces.weight = -5e-3
        self.rewards.contact_forces.params["sensor_cfg"].body_names = self.foot_link_name
        self.rewards.undesired_contacts.weight = -0.5
        self.rewards.undesired_contacts.params["sensor_cfg"].body_names = self.undesired_names


        self.rewards.lin_vel_z_l2.weight = -0.3
        self.rewards.ang_vel_xy_l2.weight = -0.2

        self.rewards.track_lin_vel_xy_exp.weight = 1.0
        self.rewards.track_ang_vel_z_exp.weight = 0.3


        self.rewards.joint_torques_l2.weight = -5e-6
        self.rewards.joint_acc_l2.weight = -5e-9
        self.rewards.joint_deviation_l1.weight = -0.5
        self.rewards.joint_deviation_l1.params["asset_cfg"].joint_names = [".*HipX.*"]
        self.rewards.joint_power.weight = -2e-5
        self.rewards.body_orientation_l2.weight = -0.8
        self.rewards.flat_orientation_l2.weight = -1.2


        # If the weight of rewards is 0, set rewards to None
        if self.__class__.__name__ == "DeeproboticsLite3RoughEnvCfg":
            self.disable_zero_weight_rewards()

        # ------------------------------Terminations------------------------------
        if self.terminations.terrain_out_of_bounds is not None:
            self.terminations.terrain_out_of_bounds.params["distance_buffer"] = 0.75

        self.terminations.illegal_contact.params["sensor_cfg"].body_names = self.link_names

        self.terminations.bad_orientation_2 = DoneTerm(
            func=_tilt_exceeds_limit,
            params={"asset_cfg": SceneEntityCfg("robot"), "xy_threshold": 0.5},
        )
        # self.terminations.illegal_contact = None

        # ------------------------------Curriculums------------------------------
        self.curriculum.command_levels.params["range_multiplier"] = (0.05, 0.7)
        # self.curriculum.command_levels = None

        # ------------------------------Commands------------------------------
        self.commands.base_velocity.ranges.lin_vel_x = (-0.2, 0.6)
        self.commands.base_velocity.ranges.lin_vel_y = (-0.2, 0.2)
        self.commands.base_velocity.ranges.ang_vel_z = (-0.4, 0.4)


def _tilt_exceeds_limit(env, asset_cfg=SceneEntityCfg("robot"), xy_threshold=0.5):
    """当机身横向倾斜超过阈值或翻转时终止。"""
    projected_gravity = env.scene[asset_cfg.name].data.projected_gravity_b
    lateral_tilt, _ = torch.max(projected_gravity[:, :2].abs(), dim=1)
    flipped = projected_gravity[:, 2] > 0
    return flipped | (lateral_tilt > xy_threshold)
