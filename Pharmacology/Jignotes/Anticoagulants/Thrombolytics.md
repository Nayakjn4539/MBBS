---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 698
---

# Thrombolytics

### Mechanism of Action
Thrombolytic Drugs, also commonly referred to as Fibrinolytics, are medications utilized to manage disorders of [[hemostasis]] by dissolving an unwanted clot (a thrombus) that has formed within a blood vessel. 

*   **Primary Mechanism:** These agents act as plasminogen activators. They achieve thrombolysis by catalyzing the conversion of the inactive precursor plasminogen into the active enzyme Fibrinolytics. 
*   **Result:** The active plasmin directly degrades the [[Coagulation Cascade)|fibrin]] meshwork of the clot, restoring blood flow and leading to reperfusion of the ischemic tissues.

> [!warning] Diagram Alert
> flowchart showing the conversion of plasminogen to plasmin by thrombolytic agents, leading to the degradation of a fibrin clot

### Classification and Key Agents
Thrombolytic Drugs can be categorized based on their origin and specificity to fibrin:

1. **t-PA Analogues** (also known as recombinant tissue plasminogen activator or rTPA): 
   *   [[Alteplase]]
   *   [[Tenecteplase]]
2. **Other Plasminogen Activators**:
   *   Streptokinase
   *   [[Direct Thrombin Inhibitors|Urokinase]]

*Note on topical use:* Streptokinase can also be formulated in combination with streptodornase for topical application or instillation into body cavities to liquefy viscous and purulent material.

### Therapeutic Indications
Thrombolytic Drugs are crucial in emergency settings where rapid dissolution of a clot is required to salvage tissue. Major indications include:
*   **Acute myocardial infarction (MI)**: Specifically indicated for ST elevation myocardial infarction (STEMI) or high-risk NSTEMI to achieve rapid reperfusion of the infarcted myocardium.
*   **Acute ischemic stroke**.
*   **[[Deep vein thrombosis]] (DVT)**.
*   **[[Pulmonary Embolism   (Concept chapter Lung)|Pulmonary embolism]] (PE)**.

> **Mnemonic for Thrombolytic Indications:**
> **MAD P**lasmin! 
> **M** - Myocardial infarction
> **A** - Acute ischemic stroke
> **D** - Deep vein thrombosis
> **P** - Pulmonary embolism

### Adverse Effects & Complications
*   **Bleeding**: The primary and most dangerous side effect of thrombolytic drug therapy. Because these drugs degrade fibrin systematically, they can provoke severe, life-threatening bleeding.
*   **Allergic reactions**: Hypersensitivity and allergic reactions are particularly associated with the use of Streptokinase. 

### Contraindications
*   The use of Thrombolytic Drugs is absolutely contraindicated in the presence of active bleeding or in patients with a high risk of spontaneous [[haemorrhage]].

### Management of Thrombolytic Toxicity (Antidote)
When life-threatening bleeding occurs following thrombolytic drug administration, reversal of the drug's effect is necessary. 
*   **Antidote of Choice:** [[Tranexamic acid]].
*   **Mechanism of Reversal:** Tranexamic acid is an antifibrinolytic drug that works by competitively inhibiting plasminogen activation, thereby preventing further [[fibrinolysis]] and halting the degradation of the clot. 

### Summary Table: Thrombolytics and Reversal

| [[Apixaban#Drug Class\|Drug Class]] | Clinical Examples | Major Adverse Effects | Reversal Agent / Antidote |
|---|---|---|---|
| **t-PA Analogues / rTPA** | Alteplase, Tenecteplase | Life-threatening Bleeding | Tranexamic acid |
| **Other Fibrinolytics** | Streptokinase, Urokinase | Bleeding, Allergic reactions | Tranexamic acid |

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
