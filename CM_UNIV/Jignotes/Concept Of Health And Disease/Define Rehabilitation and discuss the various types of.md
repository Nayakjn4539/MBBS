---
status: Exam
tags: []
subject: Community medicine
topic: Concept Of Health And Disease
up: 9
---

# Define Rehabilitation and discuss the various types of

# **Rehabilitation**

**Definition**
Rehabilitation is defined as the combined and coordinated use of medical, social, educational, and vocational measures for training and retraining the individual to the highest possible level of functional ability. It forms a core component of *tertiary prevention*, operating in the late pathogenesis phase of a disease to minimize suffering and make productive individuals out of non-productive people. 

### **Types of Rehabilitation**
Rehabilitation is a multidisciplinary approach that addresses various aspects of a patient's life to ensure complete restoration and integration into society.

**1. Medical Rehabilitation**
*   **Goal:** Restoration of physical function.
*   **Details:** It involves medical and surgical interventions, physiotherapy, occupational therapy, and the provision of orthotics or prosthetics to restore lost anatomical or physiological function.
*   **Examples:** Reconstructive surgery for a claw-hand in leprosy, applying metal calipers for a child with poliomyelitis, or muscle re-education in neurological disorders.

**2. Vocational Rehabilitation**
*   **Goal:** Restoration of the capacity to earn a livelihood.
*   **Details:** Training or retraining the affected individual in a new skill, trade, or modifying their current job environment so they can remain economically independent and not be a burden on others.
*   **Examples:** Changing the profession of a patient with severe cardiovascular disease to a desk job, or teaching basket-making, weaving, or woodwork to a physically handicapped individual.

**3. Social Rehabilitation**
*   **Goal:** Restoration of family and social relationships.
*   **Details:** Removing the social stigma associated with certain diseases and ensuring the individual is accepted back into the mainstream of community life.
*   **Examples:** Providing social assistance to a cured leprosy patient to prevent dehabilitation and ostracization, or integrating a disabled child into a normal school environment.

**4. Psychological Rehabilitation**
*   **Goal:** Restoration of personal dignity and confidence.
*   **Details:** Helping the patient cope with the mental trauma of their impairment, overcoming depression, and restoring their self-esteem. 
*   **Examples:** Psychotherapy, play therapy, and counseling for individuals dealing with the psychological aftermath of an amputation or severe paralysis.

---

### **Mnemonic for Types of Rehabilitation**
To easily recall the four pillars of rehabilitation, remember:
**<u>M</u>y <u>V</u>ery <u>S</u>pecial <u>P</u>atient**
*   **<u>M</u>** = **M**edical
*   **<u>V</u>** = **V**ocational
*   **<u>S</u>** = **S**ocial
*   **<u>P</u>** = **P**sychological

---

### **Clinical Relevance**
Rehabilitation is no longer looked upon as an extra-curricular activity of the physician; it must begin as soon as the disease is diagnosed. 
*   In **Leprosy**, *preventive rehabilitation* starts immediately with early diagnosis, care of dry, denervated skin, and the use of protective footwear (Microcellular rubber) to prevent the development of plantar ulcers.
*   In **Poliomyelitis**, physiotherapy is of vital importance and is initiated in the affected limb immediately to help weakened muscles regain strength and prevent crippling before metal calipers are applied. 

> [!warning] Diagram Alert
> Flowchart illustrating the sequence of Disease → Impairment → Disability → Handicap, highlighting Rehabilitation as the intervention at the Disability stage to halt the progression to a Handicap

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
