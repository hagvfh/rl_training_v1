# Copyright (c) 2025 Deep Robotics
# SPDX-License-Identifier: BSD 3-Clause

# Copyright (c) 2024-2025 Ziqi Fan
# SPDX-License-Identifier: Apache-2.0

from isaaclab.utils import configclass
from isaaclab_rl.rsl_rl import (
    RslRlOnPolicyRunnerCfg,
    RslRlPpoActorCriticRecurrentCfg,  # 👈 改这个类
    RslRlPpoAlgorithmCfg,
)


@configclass
class DeeproboticsLite3RoughPPORunnerCfg(RslRlOnPolicyRunnerCfg):
    num_steps_per_env = 24
    max_iterations = 50000
    save_interval = 100
    experiment_name = "deeprobotics_lite3_rough_rnn"  # 👈 改个名字方便区分
    empirical_normalization = False

    # 使用循环神经网络策略
    policy = RslRlPpoActorCriticRecurrentCfg(
        init_noise_std=1.0,
        actor_hidden_dims=[512, 256],   # RNN 版本通常少一层 MLP，LSTM 负责时序建模
        critic_hidden_dims=[512, 256],
        activation="elu",

        # 👇 新增 RNN 相关参数
        rnn_type="lstm",           # 可选: "lstm" 或 "gru"
        rnn_hidden_dim=128,       # LSTM 隐层维度
        rnn_num_layers=1,          # LSTM 层数（1~2 一般够）

        actor_obs_normalization=True,
        critic_obs_normalization=True,        
        # rnn_hidden_state_init="zero",  # 初始隐藏状态 ("zero" 或 "learned")
        # rnn_sequence_length=16,    # 每次训练展开的序列长度
        # rnn_hidden_state_detach=True,  # 是否截断反传
    )

    algorithm = RslRlPpoAlgorithmCfg(
        clip_param=0.2,
        gamma=0.99,
        lam=0.95,
        entropy_coef=0.01,
        learning_rate=3e-4,
        num_learning_epochs=5,
        num_mini_batches=4,
        schedule="adaptive", 
        # normalize_advantages=True,
        desired_kl=0.01,     
        value_loss_coef=2.0,
        use_clipped_value_loss=True,
        max_grad_norm=1.0, 
    )




@configclass
class DeeproboticsLite3FlatPPORunnerCfg(DeeproboticsLite3RoughPPORunnerCfg):
    def __post_init__(self):
        super().__post_init__()

        self.max_iterations = 10000
        self.experiment_name = "deeprobotics_lite3_flat"
