---
status: pending
tags: []
subject: Community Medicine
topic: PREVENTIVE MEDICINE IN OBSTETRICS, PAEDIATRICS AND GERIATRICS
up: 268
---

# PREVENTIVE MEDICINE IN OBSTETRICS, PAEDIATRICS AND GERIATRICS > Juvenile delinquency

### Juvenile Delinquency

**Juvenile Delinquency** refers to antisocial behavior by a minor (a person below 18 years of age) that, if committed by an adult, would be considered a crime. It embraces all deviations from normal youthful behavior, including being incorrigible, ungovernable, or habitually disobedient.

#### 1. Definitions
*   **Juvenile:** According to the Juvenile Justice (Care and Protection of Children) Act, 2000, a juvenile or child is a person who has **not completed 18 years of age**.
    *   *Note:* The Juvenile Justice Act 2015 allows children aged **16 to 18 years** in conflict with the law to be tried as adults in cases of heinous offenses.
*   **Delinquent:** A child who has committed an offence. It also includes children who are uncontrollable, victims of criminal exploitation, or habitual truants.

#### 2. Epidemiology
*   **Age:** Highest incidence is found in children aged **15 years and above**.
*   **Sex:** Incidence is significantly higher among **boys** (4 to 5 times more) than girls.
*   **Trends:** On the rise due to rapid **urbanization**, industrialization, and changing cultural patterns.

#### 3. Etiology (Causes)
The causation is multifactorial, involving an interplay of biological, social, and environmental factors.

| Category | Factors |
| :--- | :--- |
| **Biological** | • Hereditary defects<br>• Feeble-mindedness/Mental deficiency<br>• Physical defects<br>• Chromosomal anomalies (e.g., XYY syndrome is linked to aggressive behavior) |
| **Social** | • **Broken Homes:** Death of parents, separation, step-parents.<br>• **Disturbed Home Conditions:** Poverty, Alcoholism, parental neglect, ignorance.<br>• **Family Size:** Too many children leading to neglect. |
| **Environmental** | • Slum-dwelling and overcrowding.<br>• Lack of recreation facilities.<br>• Influence of media (cheap thrillers, cinema, internet).<br>• Bad company/peer pressure. |

**Mnemonic for Causes: "BAD ACTS"**
*   **B**roken homes
*   **A**lcoholism in parents
*   **D**efective heredity/Mental retardation
*   **A**bsence of recreation
*   **C**heap/Violent media influence
*   **T**oo many children (Poverty)
*   **S**lum dwelling/Urbanization

#### 4. Preventive Measures
Prevention requires a multi-sectoral approach involving the family, school, and state.

**A. Improvement of Family Life**
*   The family is the first line of defense.
*   **Parental Education:** Preparation for parenthood and mothercraft.
*   **Emotional Security:** Meeting the physical and emotional needs of the child to prevent Mental deprivation.

**B. Schooling**
*   Teachers play a vital role in detecting early signs of maladjustment.
*   Healthy **teacher-pupil relationship**.
*   Provision of recreational facilities to relieve the tedium of the classroom.

**C. Social Welfare Services**
*   Recreation facilities (Playgrounds, youth clubs).
*   **Child Guidance Clinics:** To treat behavioral problems early.
*   Educational facilities and vocational guidance.

#### 5. Legislative Framework
*   **The Children Act, 1960:** Provided for care, protection, maintenance, welfare, training, education, and rehabilitation of delinquent children.
*   **Juvenile Justice Act, 1986:** Provided a uniform legal framework.
*   **Juvenile Justice (Care and Protection of Children) Act, 2000:**
    *   Consolidated the law relating to "juveniles in conflict with law" and "children in need of care and protection".
    *   **Juvenile Justice Board:** Dealing with juveniles in conflict with law.
    *   **Child Welfare Committee:** Dealing with children in need of care and protection.
*   **Juvenile Justice Act, 2015:** Allows trial of juveniles aged 16-18 as adults for heinous crimes.

#### 6. Institutional Management & Rehabilitation
Institutional care is generally considered a last resort when non-institutional methods (adoption, foster care) are not feasible.

1.  **Observation Homes:** For temporary reception of juveniles during the pendency of any inquiry.
2.  **Special Homes:** For reception and rehabilitation of juveniles in conflict with the law.
3.  **Borstal Schools:**
    *   For adolescent offenders (usually **16–21 years**).
    *   Falls between a certified school and an adult prison.
    *   Focuses on training, education, and reformation rather than punishment.
    *   Sentence is usually for **3 years**.
4.  **Remand Homes:** Child is placed under the care of doctors and psychiatrists for physical and mental improvement pending court decisions.
5.  **Child Guidance Clinic:**
    *   Team comprises: Psychiatrist, Clinical Psychologist, Psychiatric Social Worker, Pediatrician.
    *   **Objective:** To prevent children from becoming neurotics/psychotics/delinquents in later life by adjusting them to their environment.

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
