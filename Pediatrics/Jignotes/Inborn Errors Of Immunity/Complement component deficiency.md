---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Immunity
up: 481
---

### Complement Component Deficiency

Complement component deficiencies are a rare group of inborn errors of immunity (IEI) characterized by defects in the complement cascade. These deficiencies lead to impaired opsonization, defective bacterial killing, and abnormal clearance of immune complexes. 

#### Pathophysiology
The [[complement system]] consists of multiple circulating proteins that activate sequentially via three pathways:
*   **Classical pathway**: Triggered by antibody-antigen complexes.
*   **Alternative pathway**: Continuously active at low levels, amplified by bacterial surfaces.
*   **Lectin pathway**: Activated by mannose-binding lectin binding to pathogen surfaces.

> [!warning] Diagram Alert
> flow chart illustrating the classical, alternative, and lectin complement activation pathways

Deficiencies in these pathways fail to form the membrane attack complex (MAC) or generate crucial anaphylatoxins and opsonins, leading to recurrent infections or rheumatological diseases.

#### Clinical Classification and Features
Depending on the specific complement component involved, the clinical presentation varies significantly:

*   **Early complement component deficiencies (C1 to C4)**
    *   Predispose patients to recurrent bacterial infections with encapsulated bacteria due to poor opsonization.
    *   Strongly associated with rheumatological diseases. 
    *   Deficiencies of the C1q, C2, and C4 components are classically associated with early-onset systemic lupus erythematosus (SLE).
    *   **C3 deficiency** is particularly associated with severe bacterial infections and [[glomerulonephritis]].

*   **Late complement component deficiencies (C5 to C9)**
    *   Involve the terminal complement pathway which forms the MAC.
    *   Patients have a marked predilection for [[Neisserial infections]].
    *   Should be highly suspected in children presenting with recurrent meningococcal disease or meningococcal septicemia.

*   **Properdin deficiency**
    *   Inherited in an X-linked recessive manner.
    *   Leads to increased susceptibility to encapsulated organisms, particularly *[[Neisseria meningitidis]]*.

*   **C1 esterase inhibitor deficiency (C1INH deficiency)**
    *   Inherited as an autosomal dominant trait.
    *   Results in **hereditary angioedema**.
    *   **Clinical presentation**: Recurrent episodes of non-erythematous, non-itchy [[edema]] over the face, trunk, and extremities. 
    *   Patients can present with severe [[Chronic abdominal pain|abdominal pain]] mimicking an acute abdomen (due to bowel wall edema) and potentially life-threatening laryngeal edema.

#### Diagnosis and Evaluation
The laboratory workup for suspected complement pathway defects includes:
*   **CH50 assay**: A dynamic assay of total hemolytic complement; it evaluates the overall integrity of the classical pathway and is reduced in defects of the classical pathway.
*   **AH50 assay**: Evaluates the integrity of the alternative complement pathway.
*   **Specific component levels**: Direct measurement of serum C3 levels and serum C4 levels.
*   In cases of recurrent Neisserial infections, specific assays for terminal components (C5-C9) or properdin are indicated.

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
