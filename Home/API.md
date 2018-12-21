- [1. 前后端数据交互接口设计](#1-%E5%89%8D%E5%90%8E%E7%AB%AF%E6%95%B0%E6%8D%AE%E4%BA%A4%E4%BA%92%E6%8E%A5%E5%8F%A3%E8%AE%BE%E8%AE%A1)
- [2. 具体接口](#2-%E5%85%B7%E4%BD%93%E6%8E%A5%E5%8F%A3)
  - [已完成](#%E5%B7%B2%E5%AE%8C%E6%88%90)
    - [POST /auth/login: 登录](#post-authlogin-%E7%99%BB%E5%BD%95)
    - [POST /auth/register: 注册](#post-authregister-%E6%B3%A8%E5%86%8C)
    - [POST /auth/logout: 登出](#post-authlogout-%E7%99%BB%E5%87%BA)
    - [GET /auth/info: 获取用户信息](#get-authinfo-%E8%8E%B7%E5%8F%96%E7%94%A8%E6%88%B7%E4%BF%A1%E6%81%AF)
    - [POST /auth/info 修改个人信息](#post-authinfo-%E4%BF%AE%E6%94%B9%E4%B8%AA%E4%BA%BA%E4%BF%A1%E6%81%AF)
    - [POST /auth/validate: 验证邮箱](#post-authvalidate-%E9%AA%8C%E8%AF%81%E9%82%AE%E7%AE%B1)
    - [POST /auth/reset_password 修改密码](#post-authresetpassword-%E4%BF%AE%E6%94%B9%E5%AF%86%E7%A0%81)
    - [GET /api/contests: 返回所有比赛](#get-apicontests-%E8%BF%94%E5%9B%9E%E6%89%80%E6%9C%89%E6%AF%94%E8%B5%9B)
    - [POST /api/contests: 创建一个比赛](#post-apicontests-%E5%88%9B%E5%BB%BA%E4%B8%80%E4%B8%AA%E6%AF%94%E8%B5%9B)
    - [GET /api/contests/<id\>: 获取一个比赛的详情](#get-apicontestsid-%E8%8E%B7%E5%8F%96%E4%B8%80%E4%B8%AA%E6%AF%94%E8%B5%9B%E7%9A%84%E8%AF%A6%E6%83%85)
    - [POST /api/contests/<id\>: 修改一个比赛的阶段](#post-apicontestsid-%E4%BF%AE%E6%94%B9%E4%B8%80%E4%B8%AA%E6%AF%94%E8%B5%9B%E7%9A%84%E9%98%B6%E6%AE%B5)
    - [GET /api/contests/<id\>/enroll: 获得比赛的报名表单](#get-apicontestsidenroll-%E8%8E%B7%E5%BE%97%E6%AF%94%E8%B5%9B%E7%9A%84%E6%8A%A5%E5%90%8D%E8%A1%A8%E5%8D%95)
    - [POST /api/contests/<id\>/enroll: 报名比赛](#post-apicontestsidenroll-%E6%8A%A5%E5%90%8D%E6%AF%94%E8%B5%9B)
    - [GET /api/contests/<id\>/groups: 获得一个比赛所有队伍的信息](#get-apicontestsidgroups-%E8%8E%B7%E5%BE%97%E4%B8%80%E4%B8%AA%E6%AF%94%E8%B5%9B%E6%89%80%E6%9C%89%E9%98%9F%E4%BC%8D%E7%9A%84%E4%BF%A1%E6%81%AF)
    - [POST /api/contests/<id\>/groups: 修改一个比赛某些队伍的阶段](#post-apicontestsidgroups-%E4%BF%AE%E6%94%B9%E4%B8%80%E4%B8%AA%E6%AF%94%E8%B5%9B%E6%9F%90%E4%BA%9B%E9%98%9F%E4%BC%8D%E7%9A%84%E9%98%B6%E6%AE%B5)
    - [GET /api/contests/<id\>/groups_detail: 获得一个比赛所有队伍的填写表单](#get-apicontestsidgroupsdetail-%E8%8E%B7%E5%BE%97%E4%B8%80%E4%B8%AA%E6%AF%94%E8%B5%9B%E6%89%80%E6%9C%89%E9%98%9F%E4%BC%8D%E7%9A%84%E5%A1%AB%E5%86%99%E8%A1%A8%E5%8D%95)
    - [GET /api/users: 获得平台上所有用户](#get-apiusers-%E8%8E%B7%E5%BE%97%E5%B9%B3%E5%8F%B0%E4%B8%8A%E6%89%80%E6%9C%89%E7%94%A8%E6%88%B7)
    - [GET /api/users/enrolled: 获取用户参加的所有比赛](#get-apiusersenrolled-%E8%8E%B7%E5%8F%96%E7%94%A8%E6%88%B7%E5%8F%82%E5%8A%A0%E7%9A%84%E6%89%80%E6%9C%89%E6%AF%94%E8%B5%9B)
    - [GET /api/users/created: 获取用户创建的比赛](#get-apiuserscreated-%E8%8E%B7%E5%8F%96%E7%94%A8%E6%88%B7%E5%88%9B%E5%BB%BA%E7%9A%84%E6%AF%94%E8%B5%9B)
    - [GET /api/users/judged: 获取用户评审的比赛](#get-apiusersjudged-%E8%8E%B7%E5%8F%96%E7%94%A8%E6%88%B7%E8%AF%84%E5%AE%A1%E7%9A%84%E6%AF%94%E8%B5%9B)
    - [GET /api/users/profile/\<username\> 查询用户详情](#get-apiusersprofileusername-%E6%9F%A5%E8%AF%A2%E7%94%A8%E6%88%B7%E8%AF%A6%E6%83%85)
    - [GET /api/contests/<id\>/submissions: 获得本队在比赛中某阶段的提交](#get-apicontestsidsubmissions-%E8%8E%B7%E5%BE%97%E6%9C%AC%E9%98%9F%E5%9C%A8%E6%AF%94%E8%B5%9B%E4%B8%AD%E6%9F%90%E9%98%B6%E6%AE%B5%E7%9A%84%E6%8F%90%E4%BA%A4)
    - [POST /api/contests/<id\>/submissions: 提交比赛作品](#post-apicontestsidsubmissions-%E6%8F%90%E4%BA%A4%E6%AF%94%E8%B5%9B%E4%BD%9C%E5%93%81)
    - [GET /api/judges/<id\>: 获得某比赛某阶段的评审信息](#get-apijudgesid-%E8%8E%B7%E5%BE%97%E6%9F%90%E6%AF%94%E8%B5%9B%E6%9F%90%E9%98%B6%E6%AE%B5%E7%9A%84%E8%AF%84%E5%AE%A1%E4%BF%A1%E6%81%AF)
    - [POST /api/judges/<id\>: 评委打分](#post-apijudgesid-%E8%AF%84%E5%A7%94%E6%89%93%E5%88%86)
    - [GET /api/contests/<id\>/taskstat: 返回批改统计信息](#get-apicontestsidtaskstat-%E8%BF%94%E5%9B%9E%E6%89%B9%E6%94%B9%E7%BB%9F%E8%AE%A1%E4%BF%A1%E6%81%AF)
    - [GET /api/contests/<id\>/reviewer: 返回某比赛的所有评委](#get-apicontestsidreviewer-%E8%BF%94%E5%9B%9E%E6%9F%90%E6%AF%94%E8%B5%9B%E7%9A%84%E6%89%80%E6%9C%89%E8%AF%84%E5%A7%94)
    - [POST /api/contests/<id\>/reviewer: 为比赛添加评委](#post-apicontestsidreviewer-%E4%B8%BA%E6%AF%94%E8%B5%9B%E6%B7%BB%E5%8A%A0%E8%AF%84%E5%A7%94)
    - [GET /api/contests/<id\>/criterion: 获得某阶段的评分标准](#get-apicontestsidcriterion-%E8%8E%B7%E5%BE%97%E6%9F%90%E9%98%B6%E6%AE%B5%E7%9A%84%E8%AF%84%E5%88%86%E6%A0%87%E5%87%86)
    - [POST /api/contests/<id\>/criterion: 修改某阶段的评分标准](#post-apicontestsidcriterion-%E4%BF%AE%E6%94%B9%E6%9F%90%E9%98%B6%E6%AE%B5%E7%9A%84%E8%AF%84%E5%88%86%E6%A0%87%E5%87%86)
    - [GET /api/contests/<id\>/reviewtask: 获得评委的工作完成情况](#get-apicontestsidreviewtask-%E8%8E%B7%E5%BE%97%E8%AF%84%E5%A7%94%E7%9A%84%E5%B7%A5%E4%BD%9C%E5%AE%8C%E6%88%90%E6%83%85%E5%86%B5)
    - [GET /api/contests/<id\>/submission_all: 获得某阶段所有提交](#get-apicontestsidsubmissionall-%E8%8E%B7%E5%BE%97%E6%9F%90%E9%98%B6%E6%AE%B5%E6%89%80%E6%9C%89%E6%8F%90%E4%BA%A4)
    - [POST /api/contests/<id\>/auto_assign: 自动分配评审任务](#post-apicontestsidautoassign-%E8%87%AA%E5%8A%A8%E5%88%86%E9%85%8D%E8%AF%84%E5%AE%A1%E4%BB%BB%E5%8A%A1)
    - [GET /api/contests/<id\>/notices: 获取某比赛所有公告](#get-apicontestsidnotices-%E8%8E%B7%E5%8F%96%E6%9F%90%E6%AF%94%E8%B5%9B%E6%89%80%E6%9C%89%E5%85%AC%E5%91%8A)
    - [POST /api/contests/<id\>/notices: 创建比赛公告](#post-apicontestsidnotices-%E5%88%9B%E5%BB%BA%E6%AF%94%E8%B5%9B%E5%85%AC%E5%91%8A)
    - [GET /api/contests/<contest-id\>/notices/<notice-id\>: 获取比赛公告](#get-apicontestscontest-idnoticesnotice-id-%E8%8E%B7%E5%8F%96%E6%AF%94%E8%B5%9B%E5%85%AC%E5%91%8A)
    - [PUT /api/contests/<contest-id\>/notices/<notice-id\>: 修改比赛公告](#put-apicontestscontest-idnoticesnotice-id-%E4%BF%AE%E6%94%B9%E6%AF%94%E8%B5%9B%E5%85%AC%E5%91%8A)
    - [DELETE /api/contests/<contest-id\>/notices/<notice-id\>: 删除比赛公告](#delete-apicontestscontest-idnoticesnotice-id-%E5%88%A0%E9%99%A4%E6%AF%94%E8%B5%9B%E5%85%AC%E5%91%8A)
    - [POST /api/contests/<contest-id\>/vote/: 给比赛点赞](#post-apicontestscontest-idvote-%E7%BB%99%E6%AF%94%E8%B5%9B%E7%82%B9%E8%B5%9E)
    - [GET /apiv2/messages: 获得所有未读/已读消息](#get-apiv2messages-%E8%8E%B7%E5%BE%97%E6%89%80%E6%9C%89%E6%9C%AA%E8%AF%BB%E5%B7%B2%E8%AF%BB%E6%B6%88%E6%81%AF)
    - [PUT /apiv2/messages: 将消息设为已读](#put-apiv2messages-%E5%B0%86%E6%B6%88%E6%81%AF%E8%AE%BE%E4%B8%BA%E5%B7%B2%E8%AF%BB)
    - [POST /apiv2/messages/delete: 删除消息](#post-apiv2messagesdelete-%E5%88%A0%E9%99%A4%E6%B6%88%E6%81%AF)
    - [POST /apiv2/messages: 发送消息](#post-apiv2messages-%E5%8F%91%E9%80%81%E6%B6%88%E6%81%AF)
    - [GET /apiv2/messages/unread_count：获得未读消息数](#get-apiv2messagesunreadcount%E8%8E%B7%E5%BE%97%E6%9C%AA%E8%AF%BB%E6%B6%88%E6%81%AF%E6%95%B0)
    - [GET /apiv2/contests/<contest-id\>/groups: 获得一个比赛某些队伍的信息](#get-apiv2contestscontest-idgroups-%E8%8E%B7%E5%BE%97%E4%B8%80%E4%B8%AA%E6%AF%94%E8%B5%9B%E6%9F%90%E4%BA%9B%E9%98%9F%E4%BC%8D%E7%9A%84%E4%BF%A1%E6%81%AF)
    - [POST /apiv2/contests/<contest-id\>/groups/<team-id\>/invitenew: 邀请新组员](#post-apiv2contestscontest-idgroupsteam-idinvitenew-%E9%82%80%E8%AF%B7%E6%96%B0%E7%BB%84%E5%91%98)
    - [POST /apiv2/contests/<contest-id\>/groups/<team-id\>/quit: 退出队伍](#post-apiv2contestscontest-idgroupsteam-idquit-%E9%80%80%E5%87%BA%E9%98%9F%E4%BC%8D)
    - [POST /apiv2/contests/<contest-id\>/groups/<team-id\>/lock: 锁定队伍](#post-apiv2contestscontest-idgroupsteam-idlock-%E9%94%81%E5%AE%9A%E9%98%9F%E4%BC%8D)
    - [POST /apiv2/contests/<contest-id\>/groups/<team-id\>/invitation: 回复邀请](#post-apiv2contestscontest-idgroupsteam-idinvitation-%E5%9B%9E%E5%A4%8D%E9%82%80%E8%AF%B7)
    - [POST /apiv2/contests/<contest_id\>/groups/<team-id\>/cancel: 撤销邀请](#post-apiv2contestscontestidgroupsteam-idcancel-%E6%92%A4%E9%94%80%E9%82%80%E8%AF%B7)
    - [POST /apiv2/contests/<contest-id\>/reviewers/response: 评委回复邀请](#post-apiv2contestscontest-idreviewersresponse-%E8%AF%84%E5%A7%94%E5%9B%9E%E5%A4%8D%E9%82%80%E8%AF%B7)
    - [POST /apiv2/contests/<contest_id\>/reviewers/cancel: 主办方撤销邀请](#post-apiv2contestscontestidreviewerscancel-%E4%B8%BB%E5%8A%9E%E6%96%B9%E6%92%A4%E9%94%80%E9%82%80%E8%AF%B7)
  - [未完成](#%E6%9C%AA%E5%AE%8C%E6%88%90)

# 1. 前后端数据交互接口设计

后端返回的是 json 对象, 格式为:

```javascript
{
  code: int,
  error: str,
  data: object,
}
```

其中 `code === 0` 表示请求正常, 此时 `data` 里面保存的是返回的数据. `code !== 0` 表示请求有误, 具体的错误消息在 `error` 中.

**下面的描述中, 只需要描述 `data` 域的结构**

# 2. 具体接口

## 已完成

### POST /auth/login: 登录

权限要求: 无

传入参数:

```javascript
{
  username: str,
  password: str,
}
```

返回数据:

```javascript
{
  username: str,
  email: str,
  introduction: str,
  school: str,
  individual: int,
}
```

---

### POST /auth/register: 注册

权限要求: 无

传入参数:

```javascript
{
  username: str,
  password: str,
  email: str,
  individual: int,
}
```

返回数据:

```javascript
{
  username: str,
  email: str,
  introduction: str,
  school: str,
  individual: int,
}
```

---

### POST /auth/logout: 登出

权限要求: 已登录

传入参数: 无

返回数据: 无

---

### GET /auth/info: 获取用户信息

权限要求: 已登录

传入参数: 无

返回数据:

```javascript
{
  username: str,
  email: str,
  introduction: str,
  school: str,
  individual: int,
}
```

---

### POST /auth/info 修改个人信息

权限要求: 已登录

传入参数:

```javascript
{
  introduction：str?,
  school:str?
}
```

POST 会带有数据，并且**只会带有要修改的数据**（例如只修改个人简介的话就只传 introduction）

返回数据:

```javascript
{
  username: str,
  email: str,
  introduction: str,
  school: str,
  individual: int,
}
```

---

### POST /auth/validate: 验证邮箱

权限要求: 无

传入参数:

```js
{
  token: str;
}
```

返回数据: 无

验证邮箱的网页链接会是 `http://{SITE_URL}/#/validate/{token}` 形式, 前端需要把 `token` 部分作为 POST 参数发送给后端

REQUESTED

返回数据

```javascript
{
  code: 0(on validation successful) or non-zero(on validation failed)
  error: ''(on validation successful) or '{reason}' (on validation failed)
  data: {
    // nothing
  }
}
```

---

### POST /auth/reset_password 修改密码

传入数据

```js
{
    old: str,
    new: str
}
```

不返回额外数据

---

### GET /api/contests: 返回所有比赛

权限要求: 无

传入参数:

1. `search` 比赛名称关键词
2. `subject` 比赛学科
3. `status` 比赛进行状态
4. `groupsize` 比赛队伍人数
5. `user` 比赛参赛人员名称
6. `judge` 比赛的评委
7. `sortby` 比赛排序依据
8. `from, to` 排序后的开始索引与结束索引

返回数据:

```javascript
[
  {
    id: int,
    name: str,
    subject: str,
    groupSize: int,
    enrollStart: str,
    enrollEnd: str,
    imgUrl: str,
    enrollUrl: str,
    charge: int,
    upvote: int,
    downvote: int,
    stage: int,
    procedure: [
      {
        name: str,
        startTime: str,
        endTime: str,
        stage: int
      }
    ]
  }
];
```

---

### POST /api/contests: 创建一个比赛

权限要求: 组织者账户, 已登录

传入参数:

```javascript
{
  name: str,
  subject: str,
  groupSize: int,
  enrollStart: str,
  enrollEnd: str,
  enrollForm: str,
  detail: str,
  procedure: [
    {
      name: str,
      startTime: str,
      endTime: str,
    }
  ],
  enrollUrl: str,
  imgUrl: str,
  charge: int,
  publisher: str,
}
```

返回数据: 无

---

### GET /api/contests/<id\>: 获取一个比赛的详情

权限要求: 已登录

传入参数: 无

返回数据:

```javascript
{
  id: int,
  name: str,
  subject: str,
  groupSize: int,
  enrollStart: str,
  enrollEnd: str,
  imgUrl: str,
  enrollUrl: str,
  charge: int,
  upvote: int,
  downvote: int,
  publisher: str,
  stage: int,
  procedure: [
    {
      name: str,
      startTime: str,
      endTime: str,
      stage: int,
    }
  ],
  detail: str,
  userRelated: {
    upvoteStatus: int
  }
}
```

`upvoteStatus` 的可能取值有 1 (已赞) -1 (已踩) 0 (未评)

---

### POST /api/contests/<id\>: 修改一个比赛的阶段

权限要求: 已登录

传入参数:

```javascript
{
  stage: int;
}
```

返回数据: 无

---

### GET /api/contests/<id\>/enroll: 获得比赛的报名表单

权限要求: 已登录

传入参数: 无

返回数据:

```javascript
{
  enrollForm: json;
}
```

备注：enrollForm 的格式为`[{"label":str,"description":str,"formType":str,"options":[str]}]`

---

### POST /api/contests/<id\>/enroll: 报名比赛

权限要求: 个人账户, 已登录

传入参数:

```javascript
{
  name: str,
  leaderName: str,
  members: [str],
  form: json,
}
```

返回数据:

```javascript
{
  id: int; // group id
}
```

---

### GET /api/contests/<id\>/groups: 获得一个比赛所有队伍的信息

权限要求: 已登录

传入参数: 无

返回数据:

```javascript
[
  {
    id: int,
    name: str,
    competitionId: int,
    competitionName: str,
    hasCommit: bool,
    leaderName: int,
    membersName: [int],
    rank: str,
    stage: int
  }
];
```

---

### POST /api/contests/<id\>/groups: 修改一个比赛某些队伍的阶段

权限要求: 已登录

传入参数:

```javascript
{
  group_ids: [int],
  stage: int
}
```

返回数据: 无

---

### GET /api/contests/<id\>/groups_detail: 获得一个比赛所有队伍的填写表单

权限要求: 已登录

传入参数：无

返回数据:

```javascript
[
  {
    name: str,
    info: obj
  }
];
```

---

### GET /api/users: 获得平台上所有用户

权限要求: 已登录

传入参数:

```js
{
  prefix: str?
}
```

返回数据：

```js
[
  {
    username: str
  }
];
```

---

### GET /api/users/enrolled: 获取用户参加的所有比赛

权限要求: 无

返回数据: 无

```javascript
[
  {
    group: {
      id: int,
      name: str,
      competitionId: int,
      competitionName: str,
      hasCommit: bool,
      leaderName: int,
      membersName: [int],
      rank: str,
      stage: int
    },
    contest: {
      id: int,
      name: str,
      subject: str,
      groupSize: int,
      enrollStart: str,
      enrollEnd: str,
      imgUrl: str,
      enrollUrl: str,
      charge: int,
      upvote: int,
      downvote: int,
      publisher: str,
      stage: int,
      procedure: [
        {
          name: str,
          startTime: str,
          endTime: str,
          stage: int
        }
      ]
    }
  }
];
```

---

### GET /api/users/created: 获取用户创建的比赛

权限要求: 已登录

传入参数: 无

返回参数:

```javascript
[
  {
    id: int,
    name: str,
    subject: str,
    groupSize: int,
    enrollStart: str,
    enrollEnd: str,
    detail: str,
    procedure: [
      {
        name: str,
        startTime: str,
        endTime: str,
        stage: int
      }
    ],
    enrollUrl: str,
    imgUrl: str,
    charge: int,
    upvote: int,
    downvote: int,
    publisher: str
  }
];
```

---

### GET /api/users/judged: 获取用户评审的比赛

权限要求: 已登录

传入参数: 无

返回参数:

```javascript
[
  task: {
    count: int
    done: int
  },
  contest: {
    id: int,
    name: str,
    subject: str,
    groupSize: int,
    enrollStart: str,
    enrollEnd: str,
    detail: str,
    procedure: [
      {
        name: str,
        startTime: str,
        endTime: str,
        stage: int,
      }
    ],
    enrollUrl: str,
    imgUrl: str,
    charge: int,
    upvote: int,
    downvote: int,
    publisher: str
  }
]
```

---

### GET /api/users/profile/\<username\> 查询用户详情

返回数据

```js
{
    username: str,
    email: str,
    introduction: str,
    school: str,
    individual: int
}
```

---

### GET /api/contests/<id\>/submissions: 获得本队在比赛中某阶段的提交

权限要求: 已登录

传入参数:

```javascript
{
  stage: int?
}
```

返回数据:

```javascript
{
  submissionName: str,
  url: str,
  score: float,
  reviews:[
    rating: int,
    msg: str
]
}
```

如果没有指定 `stage`, 则默认返回最新阶段的提交

---

### POST /api/contests/<id\>/submissions: 提交比赛作品

权限要求: 个人账户, 已登陆

传入参数: 格式为 FormData

```javascript
{
  file: object,
  submissionName: str,
}
```

返回参数: 无

---

### GET /api/judges/<id\>: 获得某比赛某阶段的评审信息

权限要求: 已登录

传入参数:

```javascript
{
  stage: int?
}
```

返回数据:

```javascript
{
  contest: {
    id: int,
    name: str,
    subject: str,
    groupSize: int,
    enrollStart: str,
    enrollEnd: str,
    detail: str,
    procedure: [
      {
        name: str,
        startTime: str,
        endTime: str,
        stage: int,
      }
    ],
    enrollUrl: str,
    imgUrl: str,
    charge: int,
    upvote: int,
    downvote: int,
    publisher: str
  },
  task: {
    count: int,
    done: int
  },
  submissions: [
    {
      id: int,
      submissionName: str,
      reviewed: bool,
      rating: int,
      url: str,
      extension: str,
      groupName: str,
      msg: str
    }
  ]
}
```

---

### POST /api/judges/<id\>: 评委打分

权限要求: 已登录

传入参数:

```javascript
{
  reviews: [
    {
      id: int,
      reviewed: bool,
      rating: int,
      msg: str
    }
  ];
}
```

返回参数: 无

---

### GET /api/contests/<id\>/taskstat: 返回批改统计信息

权限要求: 已登陆

传入参数：

```js
{
  stage: int;
}
```

返回数据:

```javascript
{
  totalTasks: int,
  reviewedTasks: int,
  qualifiedGroups: int,
  submittedGroups: int,
  isAssigned: bool
}
```

---

### GET /api/contests/<id\>/reviewer: 返回某比赛的所有评委

权限要求: 是那场比赛的主办方

传入参数: 

```js
  {
    all: int
  }
```

返回数据:

```js
[
  {
    username: str,
    email: str,
    school: str,
    accepted: int
  }
];
```

传入参数``all``为1的时候，会返回主办方邀请了，但是并没有确认回复的评委。``all``为0的时候，只返回主办方邀请了，并且已经同意了的评委。

---

### POST /api/contests/<id\>/reviewer: 为比赛添加评委

权限要求: 是那场比赛的主办方

传入参数:

```js
{
  username: [str];
}
```

返回数据:

无

评委并没有马上被添加，只是被邀请了。

---

### GET /api/contests/<id\>/criterion: 获得某阶段的评分标准

权限要求: 已登录

传入参数:

```js
{
  stage: int;
}
```

返回数据:

```js
{
  criterion: str;
}
```

---

### POST /api/contests/<id\>/criterion: 修改某阶段的评分标准

权限要求: 是那场比赛的主办方

参数:

```js
{
  stage: int,
  criterion: str
}
```

返回数据:

无

---

### GET /api/contests/<id\>/reviewtask: 获得评委的工作完成情况

权限要求: 比赛主办方, 已登录

传入参数:

```js
{
  stage: int;
}
```

返回数据:

```js
[
  {
    username: str,
    email: str,
    assigned: int,
    completed: int
  }
];
```

### GET /api/contests/<id\>/submission_all: 获得某阶段所有提交

权限要求: 比赛主办方, 已登录

传入参数:

```js
{
  stage: int,
}
```

返回数据:

```js
[
  {
    teamName: str,
    name: str,
    downloadUrl: str,
    score: float,
    judges: [
      {
        username: str,
        hasReviewed: bool,
        score: float,
        msg: str
      }
    ]
  }
];
```

---

### POST /api/contests/<id\>/auto_assign: 自动分配评审任务

权限要求: 主办方, 已登录

传入参数:

```js
{
  stage: int,
  serious: bool,
  maxconn: int,
  avoidField: str, // 同校回避的字段，空串表示不进行同校回避
  judges: [
    {
      username: str,
      assign: int,
    }
  ]
}
```

返回数据:

```js
{
  judges: [
    {
      username: str,
      assign: int,
    }
  ],
  groupNotFull: int,
  groupZero: int,
}
```

### GET /api/contests/<id\>/notices: 获取某比赛所有公告

权限要求: 无

传入参数: 无

返回数据:

```js
{
  notices: [
    {
      id: int,
      modifiedTime: str,
      title: str,
    }
  ],
  contest: {
    id: int,
    name: str,
    subject: str,
    groupSize: int,
    enrollStart: str,
    enrollEnd: str,
    imgUrl: str,
    enrollUrl: str,
    charge: int,
    upvote: int,
    downvote: int,
    stage: int,
    procedure: [
      {
        name: str,
        startTime: str,
        endTime: str,
        stage: int,
      }
    ]
  }
}
```

---

### POST /api/contests/<id\>/notices: 创建比赛公告

权限要求: 此比赛主办方, 已登录

传入参数:

```js
{
  title: str,
  content: str,
}
```

返回数据: 无

---

### GET /api/contests/<contest-id\>/notices/<notice-id\>: 获取比赛公告

权限要求: 无

传入参数: 无

返回数据:

```js
{
  id: int,
  competitionId: int,
  competitionName: str,
  modifiedTime: str,
  title: str,
  content: str,
}
```

---

### PUT /api/contests/<contest-id\>/notices/<notice-id\>: 修改比赛公告

权限要求: 此比赛主办方, 已登录

传入参数:

```js
{
  title: str,
  content: str,
}
```

返回数据: 无

---

### DELETE /api/contests/<contest-id\>/notices/<notice-id\>: 删除比赛公告

权限要求: 此比赛主办方, 已登录

传入参数: 无

返回数据: 无

---

### POST /api/contests/<contest-id\>/vote/: 给比赛点赞

权限要求: 已登录

传入参数:

```js
{
  upvote: int,
}
```

`upvote` 为正表示赞, `upvote` 为负表示踩

返回数据:

```js
{
  upvote: int,
  downvote: int,
  upvoteStatus: int
}
```

---

### GET /apiv2/messages: 获得所有未读/已读消息

权限要求: 已登录

传入参数:

```js
{
  isRead: int, // 0 表示未读,1表示已读
}
```

（前端直接传 int，GET 会把 int 转成字符串, 注意使用时调用一下`int()`）
返回数据:

```js
[
  {
    id: int,
    sender: str,
    content: str / object,
    sendTime: str,
    type: int
  }
];
```

`type` 可取值：

- `letter` 私信, 此时 `content` 为正文的字符串
- `system` 系统生成的消息, 此时 `content` 为正文的字符串
- `reviewer_invitation` 一条针对评委的邀请信息, 此时 `content` 为一个 json 对象, 组成为

```javascript
{
  contestName: str,
  contestId: str,
  status: int,
}
```

- `invitation` 一条尚未处理的邀请信息, 此时 `content` 为一个 json 对象, 组成为

```js
{
  leaderName: str,
  groupName: str,
  contestName: str,
  groupId: str,
  contestId: str,
  status: int,
}
```

`status` 的有如下的可能取值:

```js
{
  DEFAULT: 0,
  ACCEPTED: 1,
  REJECTED: 2,
  CANCELLED: 3
}
```

---

### PUT /apiv2/messages: 将消息设为已读

权限要求: 已登录, 消息接收方

传入参数:

```js
{
  id: int,
  type: str
}
```

返回数据: 无

---

### POST /apiv2/messages/delete: 删除消息

权限要求: 已登录, 消息接收方

传入参数:

```js
{
  id: int,
  type: str
}
```

返回数据: 无

---

### POST /apiv2/messages: 发送消息

权限要求: 已登录

传入参数:

```js
{
  peer: str,
  content: str
}
```

返回数据: 无

---

### GET /apiv2/messages/unread_count：获得未读消息数

权限要求: 已登录

传入参数: 无

返回数据:

```js
{
  count: int;
}
```

---

### GET /apiv2/contests/<contest-id\>/groups: 获得一个比赛某些队伍的信息

传入参数:

```js
{
  username: str?,
  teamId: int?,
}
```

`username` 和 `teamId` 最多指定其一, 若都未指定则返回所有用户

返回数据:

```js
[
  {
    teamId: int,
    teamName: str,
    leader: str,
    members: [str],
    invitees: [str],
    locked: bool
  }
];
```

---

### POST /apiv2/contests/<contest-id\>/groups/<team-id\>/invitenew: 邀请新组员

权限要求: 是组长, 而且队伍没有锁

转入参数:

```js
{
  username: str,
}
```

返回参数: 无

---

### POST /apiv2/contests/<contest-id\>/groups/<team-id\>/quit: 退出队伍

权限要求: 用户是队伍的一员, 而且队伍没有上锁

传入参数: 无

返回数据: 无

如果组长离队, 某个组员会被选为组长. 所有人离队后, 队伍会被解散

---

### POST /apiv2/contests/<contest-id\>/groups/<team-id\>/lock: 锁定队伍

权限要求: 队伍组长

传入参数: 无

返回数据: 无

---

### POST /apiv2/contests/<contest-id\>/groups/<team-id\>/invitation: 回复邀请

权限要求: 在邀请列表里面

传入参数:

```js
{
  accept: bool,
  form: json
}
```

返回数据: 无

无论接受还是拒绝, 系统应该给组长发一条消息

---

### POST /apiv2/contests/<contest_id\>/groups/<team-id\>/cancel: 撤销邀请

权限要求: 队伍组长

传入参数:

```js
{
  username: str,
}
```

返回数据: 无

---

### POST /apiv2/contests/<contest-id\>/reviewers/response: 评委回复邀请

权限要求: 在邀请列表里面

传入参数:

```js
{
  accept: bool,
  form: json
}
```

返回数据: 无

无论接受还是拒绝, 系统应该给主办方发一条消息

---

### POST /apiv2/contests/<contest_id\>/reviewers/cancel: 主办方撤销邀请

权限要求: 主办方

传入参数:

```js
{
  username: str,
}
```

返回数据: 无

---

## 未完成
