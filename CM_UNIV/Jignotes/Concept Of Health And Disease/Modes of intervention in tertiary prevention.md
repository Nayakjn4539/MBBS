---
status: Exam
tags: []
subject: Community medicine
topic: Concept Of Health And Disease
up: 15
---

### **Modes of Intervention in Tertiary Prevention**

Tertiary prevention signifies intervention in the *late pathogenesis phase* of a disease. When a disease process has advanced beyond its early stages, the goal is to reduce or limit impairments and disabilities, minimize suffering, and promote the patient's adjustment to irremediable conditions. 

There are **two primary modes of intervention** in tertiary prevention:
1. **Disability Limitation**
2. **Rehabilitation**

---

### **1. Disability Limitation**

The core objective of this intervention is to prevent or halt the transition of the disease process from an impairment to a handicap. 

To effectively apply disability limitation, it is crucial to understand the **Sequence of Disability**:
**Disease $\rightarrow$ Impairment $\rightarrow$ Disability $\rightarrow$ Handicap**

> [!warning] Diagram Alert
> Flowchart illustrating the sequential progression from Disease to Impairment, then Disability, and finally Handicap, using the accident/amputation example

#### **Definitions of the Sequence:**
*   **Disease:** An intrinsic pathology or abnormal condition of an organism that impairs overall function.
*   **Impairment:** Any loss or abnormality of psychological, physiological, or anatomical structure or function (e.g., loss of a foot, defective vision).
*   **Disability:** Any restriction or lack of ability (resulting from an impairment) to perform an activity in the manner or within the range considered *normal* for a human being.
*   **Handicap:** A disadvantage for a given individual, resulting from an impairment or a disability, that limits or prevents the fulfillment of a role that is normal for that individual (depending on age, sex, social, and cultural factors).

#### **Table: Conceptual Framework of Disability Limitation**
| Stage | Classification | Interpretation | Example |
| :--- | :--- | :--- | :--- |
| **1** | **Disease** | Intrinsic pathology impairing function | Severe Accident / Trauma |
| **2** | **Impairment** | Loss of anatomical structure or function | Loss of a foot / Amputation |
| **3** | **Disability** | Restriction of a routine daily activity | Cannot walk |
| **4** | **Handicap** | Psychosocial disadvantage & inability to fulfill societal roles | Unemployed and dependent on others |

> **💡 Mnemonic to remember the sequence:** 
> **D**umb **I**nterns **D**rop **H**ats
> (**D**isease $\rightarrow$ **I**mpairment $\rightarrow$ **D**isability $\rightarrow$ **H**andicap)

---

### **2. Rehabilitation**

Rehabilitation is defined as the *combined and coordinated use of medical, social, educational, and vocational measures for training and retraining the individual to the highest possible level of functional ability*. It aims to ensure social integration and active participation of the handicapped individual in the mainstream of community life.

#### **Types of Rehabilitation:**
1.  <u>**Medical Rehabilitation:**</u> Restoration of physiological or anatomical function. 
    *   *Examples:* Reconstructive surgery in leprosy, provision of prostheses/artificial limbs, or providing crutches/calipers in poliomyelitis.
2.  <u>**Vocational Rehabilitation:**</u> Restoration of the capacity to earn a livelihood and become economically independent. 
    *   *Examples:* Changing the profession of a patient to a more suitable one, vocational guidance, or specialized training.
3.  <u>**Social Rehabilitation:**</u> Restoration of family and community relationships to ensure the individual is accepted and integrated without stigma.
4.  <u>**Psychological Rehabilitation:**</u> Restoration of personal dignity, mental well-being, and self-confidence.

> **💡 Mnemonic to remember types of Rehabilitation:**
> **M**y **V**ery **S**pecial **P**atient 
> (**M**edical, **V**ocational, **S**ocial, **P**sychological)

---

### **🩺 Clinical Relevance**

*   **Poliomyelitis:** If a child develops paralytic polio (disease), it leads to paralyzed legs (impairment). The child cannot walk (disability) and is thus unable to attend school or play with peers (handicap). 
    *   *Tertiary Intervention:* Physiotherapy to prevent joint stiffness (**disability limitation**), and providing calipers for walking alongside arranging special schooling (**rehabilitation**).
*   **Leprosy:** A patient with long-standing leprosy develops nerve damage (impairment), leading to a claw-hand deformity (disability), rendering them unable to work and facing societal stigma (handicap).
    *   *Tertiary Intervention:* Administering specific treatment/physiotherapy to prevent ulceration (**disability limitation**) and performing reconstructive surgery of the hand (**medical rehabilitation**).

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
