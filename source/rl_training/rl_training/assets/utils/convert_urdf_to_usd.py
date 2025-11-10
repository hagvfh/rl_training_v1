# 导入需要的转换函数
from utils.UsdConverter import _convert_urdf  # 假设你的代码保存在 your_module.py 中

from utils.usd_converter import UsdConverter  # 导入类
# 创建类实例并调用方法
converter = UsdConverter("urdf")



def convert_robot_urdf_to_usd(urdf_file_path: str, output_usd_path: str):
    # 调用 urdf_to_usd 函数，执行 URDF 到 USD 的转换
    usd_path = _convert_urdf(
        urdf_file_path,
        output_usd_path=output_usd_path,
        merge_joints=True,  # 是否合并关节
        fix_base=True,  # 是否固定机器人基础
        joint_stiffness=100.0,  # 设置关节的刚度
        joint_damping=1.5,  # 设置关节的阻尼
        joint_target_type="position",  # 设置关节目标控制类型
        lazy=False  # 如果你不想懒加载，可以设置为 False
    )
    print(f"USD 文件已生成：{usd_path}")

# 调用转换函数并提供 URDF 和输出路径
urdf_file_path = "/home/hu/rl_training_v1/source/rl_training/data/Robots/deeprobotics/lite3_description/urdf/lite3.urdf"  # 你的机器人 URDF 文件路径
output_usd_path = "/home/hu/rl_training_v1/source/rl_training/data/Robots/deeprobotics/lite3_description/urdf/lite3.usd"  # 输出的 USD 文件路径

# 转换 URDF 文件到 USD
convert_robot_urdf_to_usd(urdf_file_path, output_usd_path)
