
# Week 01 – CIA Triad Analysis

## 1. Introduction

The CIA Triad is a fundamental model used in information security to understand and evaluate the protection of information systems.

It consists of three main principles:

- **Confidentiality:** Ensuring information is only accessible to authorised individuals.
- **Integrity:** Ensuring information remains accurate and is not modified without authorisation.
- **Availability:** Ensuring systems and information remain accessible when required.

This exercise examines different security incidents and identifies how each one affects the CIA Triad.

## 2. Security Incident Analysis

### Scenario A – University Student Data Breach

**Primary principle: Confidentiality**

A university experiences a security incident in which an unauthorised individual gains access to a database containing student names, email addresses and academic records.

The primary security failure is confidentiality because private information has been accessed by someone without permission.

**Secondary impact: Integrity**

If academic records are modified, the university may also experience an integrity failure. Incorrect grades or personal information could affect students and administrative decisions.

**Recommended security controls:**
- Role-based access control.
- Multi-factor authentication.
- Database access monitoring.
- Encryption of sensitive information.

**Lesson learned:**

Organisations must ensure that access to sensitive information is restricted to authorised users. Strong authentication and appropriate permissions reduce the likelihood of unauthorised access.

---

### Scenario B – Website Content Modification

**Primary principle: Integrity**

An organisation discovers that its website has been modified without permission. Incorrect information has replaced some of the original content.

This represents an integrity failure because the information displayed to users can no longer be trusted.

**Secondary impact: Availability**

If the website must be temporarily taken offline while the incident is investigated, availability may also be affected.

**Recommended security controls:**
- Restrict administrative permissions.
- Use secure authentication.
- Maintain regular backups.
- Monitor changes to important website files.

**Lesson learned:**

Integrity is important because users and organisations depend on accurate information. Unauthorised modifications can damage trust and lead to incorrect decisions.

---

### Scenario C – Online Service Outage

**Primary principle: Availability**

An online service becomes unavailable following an unexpected increase in traffic. Legitimate users cannot access the platform.

The main security concern is availability because the service cannot be accessed when required.

**Secondary impact: Confidentiality**

Confidentiality could also be affected if the outage is connected to a wider security incident involving unauthorised access, although this is not established in this scenario.

**Recommended security controls:**
- Traffic monitoring.
- Redundant infrastructure.
- Incident response procedures.
- Appropriate service protection and recovery arrangements.

**Lesson learned:**

Organisations must plan for service interruptions. Maintaining backups, redundancy and recovery procedures can help reduce the impact of availability failures.

---

### Scenario D – Ransomware Incident

**Primary principle: Availability**

A business discovers that important business files have become inaccessible following a ransomware incident.

The availability of information has been affected because employees can no longer access resources needed for normal operations.

**Secondary impact: Integrity and Confidentiality**

Integrity may be affected if files are altered or corrupted. Confidentiality may also be affected if sensitive information has been accessed or copied by unauthorised individuals.

**Recommended security controls:**
- Regular offline or isolated backups.
- Endpoint protection.
- Access restrictions.
- Security awareness training.
- Incident response and recovery planning.

**Lesson learned:**

Ransomware can affect several security principles simultaneously. Organisations should prepare recovery procedures and ensure important information can be restored.

---

## 3. Comparison Table

| Scenario | Primary Principle | Secondary Principle |
|---|---|---|
| University data breach | Confidentiality | Integrity |
| Website modification | Integrity | Availability |
| Online service outage | Availability | Confidentiality (conditional) |
| Ransomware incident | Availability | Integrity and Confidentiality |

## 4. Technical Discussion

The four scenarios demonstrate that confidentiality, integrity and availability are interconnected.

A confidentiality failure can expose personal information, while an integrity failure can make information unreliable. Availability failures can prevent organisations and individuals from accessing essential services.

It is also important to recognise that one incident can affect multiple principles. For example, ransomware can prevent access to information while also creating risks involving data modification and disclosure.

The CIA Triad provides a useful framework for identifying the primary security objective affected by an incident and selecting appropriate security controls.

## 5. Personal Reflection

This exercise helped me understand how the CIA Triad can be applied to practical security situations rather than simply memorising its definitions.

Initially, I considered the three principles as separate areas of security. However, analysing the scenarios demonstrated that a single incident can affect multiple principles at the same time.

One challenge was identifying the primary principle when an incident had several possible consequences. I addressed this by considering the most direct security failure first and then identifying secondary impacts separately.

I also learned that security controls should be selected according to the type of risk. For example, encryption and access control are important for confidentiality, while backups and recovery planning are particularly relevant to availability.

Overall, this exercise improved my understanding of how security principles support the protection of information systems.

## 6. Evidence

**Evidence 1 – CIA Triad Analysis**

![Insert evidence screenshot here](evidence/cia-analysis.png)

**Evidence 2 – Completed exercise**

![Insert evidence screenshot here](evidence/completed-exercise.png)



## 7. Conclusion

The CIA Triad provides a foundation for understanding information security.

By analysing different scenarios, I developed a better understanding of how confidentiality, integrity and availability failures occur and how appropriate security controls can reduce their impact.
