---
status: pending
tags: []
subject: Physiology
topic: Menstrual Cycle
up: 1047
---

# Dysmenorrhea

**Definition**
Dysmenorrhea is defined as painful [[menstruation]] characterized by severe menstrual cramps. It is a very common menstrual disorder, particularly in young women, and the severe symptoms quite often disappear or significantly diminish after a woman's first pregnancy.

**Pathophysiology and Causes**
The primary physiological cause of dysmenorrhea is the excessive accumulation of [[prostaglandins]] in the [[uterus]]. 
*   **Prostaglandin Build-up**: As the endometrium breaks down during the [[menstrual phase]], prostaglandins are released in large amounts.
*   **Uterine Contractions**: The high concentration of prostaglandins heavily stimulates the myometrium, causing intense and painful uterine contractions.
*   **Vasoconstriction**: These biochemical mediators also provoke strong vasoconstriction of the local blood vessels supplying the uterus. The combination of severe contractions and restricted blood flow leads to temporary tissue ischemia, which is perceived as acute, cramping pain.

> [!warning] Diagram Alert
> flowchart showing the sequence from endometrial shedding to prostaglandin accumulation, resulting in intense uterine contractions and vasoconstriction leading to painful menstruation

**Management and Treatment**
Because the symptoms are directly driven by elevated levels of prostaglandins, the most effective symptomatic relief is achieved by blocking their production.
*   **Prostaglandin Synthesis Inhibitors**: Patients are typically treated with medications that act as inhibitors of prostaglandin synthesis, such as NSAIDs.
*   By reducing prostaglandin levels, these drugs directly relieve the hyperactive uterine contractions and reverse the vasoconstriction, effectively mitigating the pelvic pain.

| Aspect | Characteristic of Dysmenorrhea |
| :--- | :--- |
| **Core Symptom** | Painful menstruation / severe menstrual cramps |
| **Primary Etiology** | Prostaglandin accumulation in the uterus |
| **Physiological Effects** | Uterine contractions and local vasoconstriction |
| **Demographic Trend** | Common in young women; often improves after the first pregnancy |
| **Primary Treatment** | Inhibitors of prostaglandin synthesis |

**Mnemonic**
To easily remember the mechanism and treatment for Dysmenorrhea, think of **"PGs cause Painful Cramps"**:
*   **P**rostaglandin accumulation
*   **G**enerates severe Uterine contractions
*   **P**roduces Vasoconstriction
*   **C**ured by Cyclooxygenase inhibitors (Inhibitors of prostaglandin synthesis)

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
