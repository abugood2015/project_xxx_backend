CREATE TABLE `job_info` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `app_name` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '业务线',
  `name` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '' COMMENT '作业名称',
  `description` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '任务描述',
  `job_mode` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '' COMMENT '运行模式，batch or stream',
  `source_type` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '' COMMENT '输入类型',
  `sink_type` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '' COMMENT '输出类型',
  `source_name` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '' COMMENT '输入源名称',
  `user_name` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '' COMMENT '用户名',
  `env` text COLLATE utf8mb4_unicode_ci COMMENT 'env配置',
  `config` text COLLATE utf8mb4_unicode_ci COMMENT '最终的config',
  `url` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '' COMMENT '作业底层对应的ds或xxxflow地址',
  `status` tinyint(4) DEFAULT '0' COMMENT '状态, 0未处理, 1成功处理, -1失败.',
  `c_time` timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `u_time` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '最后一次修改时间',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='job基本信息表';

CREATE TABLE `job_line` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `job_id` int(11) DEFAULT NULL COMMENT '作业Id',
  `input_plugin_id` int(11) DEFAULT NULL COMMENT '上游算子Id',
  `output_plugin_id` int(11) DEFAULT NULL COMMENT '下游算子Id',
  `c_time` timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `u_time` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '最后一次修改时间',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='job的算子连线表';

CREATE TABLE `job_plugin` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `job_id` int(11) DEFAULT NULL COMMENT '作业Id',
  `plugin_type` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT '' COMMENT '算子类型，source,sink,transform',
  `connect_type` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '连接类型，jdbc,hive等',
  `name` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '' COMMENT '算子名称',
  `config` text COLLATE utf8mb4_unicode_ci COMMENT '算子一些特定配置，json文本',
  `output_schema` text COLLATE utf8mb4_unicode_ci COMMENT '输出schema',
  `c_time` timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `u_time` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '最后一次修改时间',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='job的算子信息表';


CREATE TABLE `mq_event_schema` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `event_name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '' COMMENT '事件名，会用于创建任务名和hive表名',
  `app_id` int(11) NOT NULL DEFAULT 0 COMMENT '业务线',
  `mq_type` tinyint(4) NOT NULL DEFAULT 0 COMMENT '1代表kafka,2代表pulsar',
  `cluster_id` int(11) NOT NULL DEFAULT -1  COMMENT '消息队列集群id',
  `topic` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '' COMMENT 'topic名称',
  `data_format`tinyint(4) NOT NULL DEFAULT 0 COMMENT 'topic的数据格式，0代表json，1代表pb',
  `description` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '描述',
  `user_name` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '' COMMENT '创建用户',
  `schema_file` text COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'topic的avro schema信息',
  `time_field_name` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT '' COMMENT '时间分区字段',
  `time_field_type` tinyint(4)  DEFAULT '-1' COMMENT '时间分区字段类型，0是DateTime类型，1是Timestamp类型',
  `is_hour_partitions` tinyint(4) DEFAULT 0 COMMENT '是否小时分区，0不是，1是',
  `c_time` timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `u_time` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '最后一次修改时间',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='消息队列topic对应schema表';

CREATE TABLE `column_type` (
  `id` int(11)  NOT NULL AUTO_INCREMENT,
  `name` varchar(50) NOT NULL DEFAULT '' COMMENT '字段类型名称',
  `create_time`timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `remark` varchar(200) NOT NULL  DEFAULT '' COMMENT '备注',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COMMENT='字段类型表';


CREATE TABLE `column_info`(
    `id` bigint(20)  NOT NULL AUTO_INCREMENT,
    `parent_id` bigint(20) NOT NULL DEFAULT -1 COMMENT '父字段id',
    `name` varchar(50) NOT NULL DEFAULT '' COMMENT '字段名称',
    `type_id` int(11) NOT NULL  DEFAULT -1 COMMENT '字段类型id',
    `status` tinyint(4) NOT NULL DEFAULT '1' COMMENT '字段状态 ，-1 删除 0-停用 1-启用',
    `create_time`timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    `update_time`timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '最后一次修改时间',
    `remark` varchar(200) NOT NULL  DEFAULT '' COMMENT '备注',
    PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COMMENT='字段表';

CREATE TABLE `event_column_relation`(
    `id` bigint(20)  NOT NULL AUTO_INCREMENT,
    `event_id` bigint(20) NOT NULL DEFAULT -1 COMMENT '事件id',
    `event_type` int(11) NOT NULL DEFAULT -1 COMMENT '事件类型',
    `column_id` bigint(20) NOT NULL DEFAULT -1 COMMENT '字段id',
    `create_time`timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    `update_time`timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '最后一次修改时间',
    `remark` varchar(200) NOT NULL  DEFAULT '' COMMENT '备注',
    PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COMMENT='事件字段关系表';


CREATE TABLE `data_source` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `app_id` int(11) NOT NULL DEFAULT 0 COMMENT '业务线',
  `name` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '' COMMENT '数据源名称',
  `source_type` int(11) NOT NULL DEFAULT -1 COMMENT '数据源类型',
  `status` tinyint(4) DEFAULT '0' COMMENT '状态,0 待审核,1 已审核, -1已下线',
  `user_name` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '' COMMENT '创建用户',
  `c_time` timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `u_time` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '最后一次修改时间',
  `remark` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '' COMMENT '备注',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COMMENT='数据源信息表';

CREATE TABLE `data_source_type` (
    `id` int(11) NOT NULL AUTO_INCREMENT,
    `name` varchar(50) NOT NULL DEFAULT '' COMMENT '数据源类型名称',
    `c_time` timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    `u_time` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '最后一次修改时间',
    `remark` varchar(200) NOT NULL DEFAULT '' COMMENT '备注',
    PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COMMENT='数据源类型表';



