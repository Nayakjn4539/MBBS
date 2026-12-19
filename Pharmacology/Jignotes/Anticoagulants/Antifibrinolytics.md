---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 703
---

# Antifibrinolytics

**Mechanism of Action**
*   **Antifibrinolytic drugs** are pharmacological agents that promote **[[hemostasis]]** by preventing the dissolution of formed **blood clots**.
*   They act primarily by inhibiting **plasminogen activation**, which directly prevents **[[fibrinolysis]]** (the enzymatic breakdown of **[[Coagulation Cascade)|fibrin]]** into **fibrin degradation products**).

> [!warning] Diagram Alert
> Flowchart showing the coagulation cascade focusing on the inhibition of plasminogen to plasmin conversion by antifibrinolytic drugs

**Key Drugs in the Class**
The major medications in this category include:
1.  **[[Tranexamic acid]]**
2.  **[[Epsilon amino-caproic acid]]** (**EACA**)

> **Mnemonic for Antifibrinolytic Drugs:**
> **TEA**
> **T**ranexamic acid
> **E**psilon **A**mino-caproic acid (EACA)
> *Action:* Stops the clot from melting away in the blood like sugar in hot **TEA**.

**Pharmacokinetics & Administration**
*   **Routes**: **Tranexamic acid** and other agents in this class can be administered via the **oral route** or through **intravenous injection** (**IV injection**).

**Therapeutic Uses and Indications**
These agents are specifically utilized in conditions characterized by excessive bleeding or a high risk of **[[haemorrhage]]**.

*   **Post-Operative Bleeding**: Management of localized **haemorrhage** following highly vascular surgeries such as **[[prostatectomy]]** or **dental extraction**.
*   **Gynecological Disorders**: Serves as a highly effective, non-hormonal treatment for **menorrhagia** (excessive **menstrual blood loss**).
*   **Thrombolytic Toxicity**: Acts as a specific antidote to treat life-threatening bleeding complications caused by **thrombolytic drug administration** (e.g., reversing the effects of clot-busting drugs).
*   **Hereditary Angio-oedema**: Used for the prevention of attacks and the termination of acute episodes of **hereditary angio-oedema**.
*   **Bleeding Disorders**: Utilized as an adjunctive therapeutic option in the management of **mild hemophilia**.

**Summary of Clinical Utility**

| Indication | Clinical Context / Rationale |
| :--- | :--- |
| **Surgical Haemorrhage** | Post-**prostatectomy** or post-**dental extraction** to stabilize the **blood clot** locally. |
| **Menorrhagia** | Administered to effectively decrease excessive **menstrual blood loss**. |
| **Thrombolytic Overdose** | Reverses the effect of **thrombolytic drugs** during life-threatening bleeding episodes. |
| **Hereditary Angio-oedema** | Administered to prevent or terminate acute attacks. |
| **Mild Hemophilia** | Acts as an adjunct to prevent bleeding, often integrated into regimens with agents like **DDAVP**. |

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
