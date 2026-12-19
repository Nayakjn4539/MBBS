---
status: pending
tags: []
subject: Pediatrics
topic: Developmental And Behavioural Disorders
up: 28
---

# Conduct Disorders

### Definition

Conduct disorder is a psychiatric syndrome characterized by a repetitive and persistent pattern of behaviors that violate societal norms and the basic rights of other people. The pattern of disruptive behavior must be present for a period of at least one year and causes significant disruption in the child's environment, such as at home, in school, or within the neighborhood.

### Epidemiology

*   The incidence of conduct disorder varies from approximately **2% to 10%** in the mid-childhood years, heavily dependent on the socio-economic and cultural population being served.

### Aetiology and Risk Factors

The development of social behavior is influenced by both cognitive/behavioral factors (consistent rewards/reprimands) and psychodynamic factors (quality of the child-parent relationship). Disruptions in these areas lead to increased risk.

**1. Family and Parenting Factors**
*   **Discordant Family Norms:** Families where parents have a criminal record or exhibit anti-social behavior.
*   **Inconsistent Discipline:** Parents who offer no clear guidelines, being highly punitive on one occasion and amused by the inappropriate behavior on another.
*   **Family Dysfunction:** Unclear family roles (e.g., an elder sibling taking over parenting duties because the mother is not coping), parental personality disorder, or parental substance misuse.

**2. Community and Social Factors**
*   **Socioeconomic Deprivation:** Poverty and placement in unpopular, socially deprived housing schemes.
*   **Peer Influence:** High exposure to a peer group with high delinquency rates, compounding the negative cycle of behavior.

**3. Educational Factors**
*   **School Culture:** A punitive or unsupportive school culture can alienate a vulnerable child.
*   **Unrecognized Learning Issues:** Missed specific learning difficulties (like dyslexia). A child with average intelligence but a learning disability may be unfairly labeled as "lazy", leading to poor grades, loss of motivation, and a depressive or angry attitude towards school.

**4. Child and Constitutional Factors**
*   **Co-morbid Conditions:** An underlying [[Attention deficit hyperactivity disorder]] (ADHD) is a major predisposing factor. Hyperkinetic children with poor concentration are inherently difficult to discipline. 
*   **Temperament:** A "difficult" temperament that does not respond to conventional parenting methods.
*   **Early Emotional Deprivation:** Institutional care or upbringing by a mentally disordered parent can lead to attachment disorders, which often evolve into conduct problems. 
*   **Chronic Illness:** Children with long-term illnesses or handicaps who feel vulnerable may overreact aggressively to prove they are a force to be reckoned with.

### Clinical Features

*   **Aggressive and Destructive Acts:** Physical aggression, stealing, truancy, and deliberate destruction of property.
*   **Academic Decline:** Children with conduct disorders often fall behind in reading and other school attainments.
*   **Attachment-Related Signs (if applicable):** If the disorder stems from early emotional deprivation, the child may display profound relationship difficulties, abnormal social contact (such as *"frozen watchfulness"* or indiscriminate friendliness), continuing rages, and toddler-like behavior persisting for years. 
*   **Masked Depression:** Sometimes, depression in children can manifest as stealing or intentional under-functioning, acting out an internal "I am bad" feeling.

> [!warning] Diagram Alert
> flowchart showing the multifactorial risk factors (family, school, community, constitutional) converging into the clinical presentation of conduct disorder

### Comorbidities and Sequelae

*   **ADHD:** There is a strong overlap; children with ADHD have a high risk of developing conduct disorder in later childhood.
*   **Learning Disabilities:** Children with learning difficulties have a notably increased rate of conduct problems.
*   **Long-Term Progression:** If left unmanaged, conduct disorder has a high risk of progressing to [[juvenile delinquency]] (coming into conflict with the juvenile justice system for criminal acts), adult anti-social behavior, and alcoholism.

### Management

The approach to managing conduct disorder must be multidisciplinary, involving the physician, family, school, and mental health professionals.

*   **Medical Evaluation and Identification:** The primary medical skill lies in identifying and treating underlying predisposing conditions, especially Attention deficit hyperactivity disorder and specific learning difficulties.
*   **Psychological Therapies:**
    *   *Cognitive and Behavioural Models:* Establishing consistent rewards for positive behavior and reprimands for negative behavior, alongside exposure to pro-social attitudes.
    *   *Psychodynamic Approach:* Focusing on improving the quality of the attachment and relationship between the child and their parents/carers.
*   **Psychotherapy and Behavioural Therapy:** These are the cornerstones of direct management for the child to alter repetitive destructive patterns.
*   **Educational Support:** Involving an educational psychologist to assess learning needs. Encouraging the child and making them feel valued within the school environment helps foster a positive identification with teachers rather than a delinquent peer group.
*   **Family and Social Support:** Interventions to support parenting and resolve family dysfunction, often involving a social worker.
*   **Pharmacotherapy:** While there is no specific drug for conduct disorder itself, medications (such as methylphenidate or atomoxetine) are highly effective if there is an underlying, co-morbid ADHD driving the impulsivity and oppositional behavior.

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
