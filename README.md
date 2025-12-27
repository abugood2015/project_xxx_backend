# xxx_backend

xxx管理平台后端
http://wiki.xxx.com/pages/viewpage.action?pageId=1040744998

数据源类型：data_source_type表的id
- 1：kafka
- 2：pulsar
- 3：hive

响应码对应问题：
- 0：成功
- 200：请求成功但是业务逻辑错误
- 501：source_type not supported
- 502：校验不通过
