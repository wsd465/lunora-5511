# 台座刚体缓存

每镜 01_project/SH0x0.blend 的 Scene Properties → Rigid Body World → Cache 中保存了内嵌烘焙，范围为 −35 至 240 帧，拍摄范围为 1 至 240 帧。Ground 是被动碰撞体，Plinth 是主动刚体。负帧用于台座落稳。展台、骨架和产品随台座运动。膏体和水纹使用固定曲面，旋盖使用骨骼动画，无其他仿真缓存。

如需改碰撞形状，请在副本中释放烘焙，回到 −35 帧，重新烘焙至 240 帧，再回到第 1 帧保存。逐镜缓存状态在 cache.json，SH040 副本重烘前后的高度记录在 08_preview/Checks/controls.json。原工程保留已烘焙版本。
