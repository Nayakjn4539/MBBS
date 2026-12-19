---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 308
---

# Define Juvenile delinquency

### **<u>Juvenile Delinquency</u>**

**Definition**
A **delinquent** is a child who shows deviation from normal behavior and has committed an offence (e.g., theft, burglary, sexual assault, or murder). 
According to the *Children Act, 1960* of India, a delinquent is defined simply as "a child who has committed an offence". In a broader sense, delinquency is not just about "juvenile crime"; it embraces all deviations from normal youthful behavior, including being incorrigible, ungovernable, habitually disobedient, and deserting home to mix with immoral people.

*   **Age Criteria:** Historically, a juvenile was defined as a boy under 16 years and a girl under 18 years. However, under newer guidelines (e.g., the *Juvenile Justice Act*), a juvenile in India is universally defined as a boy or girl who has not completed 18 years of age.

**Epidemiological Features**
*   **Age:** The highest incidence of delinquency is found in children aged 15 years and above.
*   **Gender:** The incidence among boys is 4 to 5 times higher than among girls.

---

### **<u>Causes of Juvenile Delinquency</u>**

The etiology of juvenile delinquency is multifactorial and spans across genetic, familial, and environmental domains. 

**Table: Categorization of Causes**

| Category                         | Specific Risk Factors                                                                                                                                                                                                           |
| :------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Biological Causes**            | Hereditary defects, feeble-mindedness, physical defects, and glandular imbalance. Chromosomal anomalies (like the XYY syndrome) are heavily associated with severe personality disturbances and tendencies for crime.           |
| **Social Causes**                | **Broken homes:** Death of parents, separation, or presence of step-parents.<br>**Disturbed home conditions:** Poverty, parental alcoholism, parental neglect, ignorance about child care, and too many children in the family. |
| **Environmental & Other Causes** | Absence of recreational facilities, cheap recreation, exposure to sex-thrillers, rapid urbanization and industrialization, slum-dwelling, drug addiction, and modern ways of living.                                            |

**🌟 Mnemonic to remember the Causes:**
Remember the phrase **"BAD BOYS"**
*   **B**roken homes (death/separation of parents).
*   **A**lcoholism & Addiction in parents or self.
*   **D**efective genetics (Biological causes like XYY syndrome).
*   **B**ad environment (Slums, lack of recreation, bad company).
*   **O**vercrowding (Too many children, poverty).
*   **Y**outhful rebellion (Modern ways of living, media influence).
*   **S**ocial maladjustment.

---

### **<u>Prevention and Control Measures</u>**

Preventing juvenile delinquency requires a holistic societal and legal approach, often grouped under the umbrella of *Social Defence*.

**1. Improvement of Family Life**
A well-adjusted family can effectively stem the tide of delinquency. Parents should be prepared for parenthood, and the emotional, psychological, and physical needs of the children must be appreciated and met. 

**2. Schooling and Education**
The school comes right after the home in shaping the behavior of children. 
*   Maintaining a **healthy teacher-pupil relationship** is paramount. 
*   The school teacher plays a critical role in detecting early signs of psychological or social maladjustment.

**3. Social Welfare Services**
Providing adequate community-level services is essential to divert youthful energy into positive channels. These include:
*   Creation of healthy recreation facilities and public parks.
*   Parent-counselling services.
*   Adequate general health and educational facilities.

**4. Child Guidance Clinics (CGC)**
Child guidance clinics are intended to deal directly with problems of juvenile delinquency and children who are not fully adjusted to their environment. A multidisciplinary team (psychiatrist, clinical psychologist, social worker) works to prevent children from becoming neurotics or psychotics in later adult life.

**5. Legislative and Institutional Framework**
The *Children Act, 1960* and the *Juvenile Justice Act, 1986/2000* provide specialized frameworks for the care, protection, maintenance, training, and rehabilitation of delinquent children. 
The infrastructure designed to handle delinquents focuses on *reformation* rather than strict punishment:
*   **Juvenile/Children’s Courts** and Child Welfare Boards.
*   **Remand Homes:** Where the child is placed under the care of doctors and psychiatrists for physical and mental assessment.
*   **Certified Schools & Children Homes:** For basic education and care.
*   **Borstals:** Specialized institutions for adolescent boys (over 16 years) who are too difficult to be handled in certified schools. They provide education and moral training over a typical 3-year sentence to keep them away from adult prisons.

> [!warning] Diagram Alert
> Flowchart showing the pathway of a delinquent child through the Juvenile Justice System, starting from Juvenile Courts, moving to Remand Homes for assessment, and branching into Certified Schools or Borstals for rehabilitation and vocational training.

---

### **<u>Clinical & Public Health Relevance</u>**
In Community Medicine, juvenile delinquency is a classic example of **Social Pathology**—where adverse social conditions (poverty, broken homes) directly manifest as deviations in health and behavior. Delinquent youth are a highly vulnerable "at-risk" demographic for acquiring STIs (including HIV), substance abuse disorders, and severe mental health crises (such as suicidal tendencies). Medical officers and Primary Health Care (PHC) staff must recognize behavioral red flags early (e.g., truancy, aggression, bed-wetting) and refer families to Child Guidance Clinics for prompt psychiatric and social intervention.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
