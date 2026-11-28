create table helpdesk_tickets (
    ticket_id int primary key,
    employee varchar(50),
    department varchar(30),
    category varchar(30),
    priority varchar(20),
    status varchar(20),
    resolution_hours decimal(8,2),
    sla_hours decimal(8,2)
);
 
insert into helpdesk_tickets
(ticket_id, employee, department, category, priority, status, resolution_hours, sla_hours)
values
(101, 'Rahul', 'HR', 'Hardware', 'High', 'Closed', 6, 8),
(102, 'Priya', 'Finance', 'Software', 'Medium', 'Closed', 30, 24),
(103, 'Amit', 'IT', 'Access', 'High', 'Open', NULL, 4),
(104, 'Neha', 'Sales', 'Network', 'Critical', 'Closed', 5, 4),
(105, 'Rohan', 'HR', 'Software', 'Low', 'Closed', 20, 48),
(106, 'Anjali', 'Finance', 'Hardware', 'Medium', 'Closed', 12, 24),
(107, 'Arjun', 'Sales', 'Access', 'High', 'Closed', 3, 4),
(108, 'Meera', 'IT', 'Network', 'Medium', 'Open', NULL, 8),
(109, 'Kabir', 'Finance', 'Access', 'Critical', 'Closed', 10, 8),
(110, 'Isha', 'HR', 'Network', 'Low', 'Closed', 40, 48),
(111, 'Dev', 'IT', 'Hardware', 'High', 'Closed', 9, 8),
(112, 'Sara', 'Sales', 'Software', 'Medium', 'Closed', 18, 24),
(113, 'Nikhil', 'Finance', 'Network', 'High', 'Open', NULL, 12),
(114, 'Pooja', 'HR', 'Access', 'Medium', 'Closed', 7, 8),
(115, 'Vikram', 'IT', 'Software', 'Critical', 'Closed', 2, 4),
(116, 'Tara', 'Sales', 'Hardware', 'Low', 'Open', NULL, 24);
 
-- 1
select * from helpdesk_tickets order by ticket_id;
-- 2
select count(*) as total from helpdesk_tickets;
-- 3
select status, count(*) as total from helpdesk_tickets group by status;
-- 4
select priority, count(*) as total from helpdesk_tickets group by priority;
-- 5
select department, count(*) as total from helpdesk_tickets group by department;
-- 6
select category, count(*) as total from helpdesk_tickets group by category order by category;
-- 7
select round(avg(resolution_hours), 2) as avg_hours from helpdesk_tickets where status = 'Closed';
-- 8
select ticket_id, employee, resolution_hours, sla_hours
from helpdesk_tickets
where status = 'Closed' and resolution_hours > sla_hours;
-- 9
select count(*) as breaches from helpdesk_tickets
where status = 'Closed' and resolution_hours > sla_hours;
-- 10
select * from helpdesk_tickets where priority = 'Critical' order by department;
-- 11
select department, count(*) as total from helpdesk_tickets
group by department having count(*) >= 4;
-- 12
select ticket_id, status,
  case
    when status = 'Open' then 'Pending'
    when resolution_hours > sla_hours then 'Breached'
    else 'Within SLA'
  end as sla_result
from helpdesk_tickets;
-- 13
select ticket_id, employee, resolution_hours from helpdesk_tickets
where resolution_hours > (select avg(resolution_hours) from helpdesk_tickets where status = 'Closed');
-- 14
select department, count(*) as total_tickets,
       sum(case when status = 'Closed' then 1 else 0 end) as closed_tickets
from helpdesk_tickets group by department;
-- 15 (bonus)
select department, count(*) as total,
       dense_rank() over (order by count(*) desc) as rank_no
from helpdesk_tickets group by department;
 
 
 