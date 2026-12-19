---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 717
---

# Abiciximab

### Abciximab

Abciximab is a potent parenterally administered antiplatelet agent that functions as a glycoprotein IIb/IIIa inhibitor. While often discussed within the broader context of anticoagulants and antithrombotic drugs in cardiovascular pharmacology, it specifically targets [[Platelets|platelet aggregation]] rather than the coagulation cascade directly.

#### Mechanism of Action
Abciximab is a monoclonal antibody fragment that binds directly to the glycoprotein IIb/IIIa receptor (also known as GPIIb/IIIa) on the surface membrane of platelets. 
*   **Normal Physiology:** The GPIIb/IIIa receptor is the major receptor involved in platelet cross-linking. When activated, it binds [[fibrinogen]] and von Willebrand factor.
*   **Drug Action:** By blocking this receptor, Abciximab prevents the binding of fibrinogen, effectively halting the final common pathway of platelet aggregation and preventing the formation of an arterial thrombus.

> [!warning] Diagram Alert
> Mechanism of action of Abciximab showing the blockade of the GPIIb/IIIa receptor on the platelet surface, preventing fibrinogen from cross-linking adjacent platelets

#### Pharmacokinetics
| Parameter | Pharmacokinetic Profile |
| :--- | :--- |
| **Route of Administration** | Intravenous injection (IV) |
| **Onset of Action** | Rapid, typically **< 10–30 minutes** |
| **Reversibility** | Irreversible binding, but platelet function gradually recovers as new platelets are formed or drug dissociates over time. |

#### Therapeutic Uses
Abciximab is primarily used in acute cardiovascular settings to prevent ischemic complications. Its clinical indications include:
*   **Non-ST elevation myocardial infarction (NSTEMI)**.
*   **Percutaneous coronary intervention (PCI)** (commonly administered in the cath lab to prevent [[thrombosis]] during balloon angioplasty or stent placement).
*   **Unstable angina**.

#### Adverse Effects
Because it is a profound inhibitor of platelet function, it carries significant risks:
*   **Thrombocytopenia**: A severe drop in platelet count requiring vigilant monitoring.
*   **Bleeding**: The most critical risk, ranging from minor oozing at access sites to severe internal hemorrhage.
*   **Cardiovascular:** **Hypotension**.
*   **Gastrointestinal:** **Nausea** and **[[Vomiting]]**.

#### Drug Interactions
Caution must be exercised when co-administering Abciximab with other medications or supplements that increase the risk of bleeding. Concurrent use is carefully weighed against the risks of:
*   **Ginkgo biloba** (herbal supplement known to increase bleeding risk).
*   Other **antiplatelets** and **[[Aspirin (Acetyl Salicylic Acid)|salicylates]]** (e.g., [[Aspirin#Aspirin|Aspirin]]).
*   **[[Selective serotonin reuptake inhibitors]] (SSRIs)**.
*   **Serotonin-norepinephrine reuptake inhibitors (SNRIs)**.

#### Monitoring Parameters
Patients receiving Abciximab require strict laboratory and clinical monitoring to prevent and rapidly address severe bleeding or thrombocytopenia. Required monitoring parameters include:
*   **Activated partial thromboplastin time (APTT)**.
*   **[[Hemoglobin]] and hematocrit (H/H)** to monitor for occult blood loss.
*   **Platelet count** (checked at baseline and periodically after administration).
*   **Thrombin time**.

---

### Mnemonics

To easily remember the most high-yield exam points for Abciximab, use the **"ABC"** mnemonic:
*   **A** - **A**cute coronary syndrome (**NSTEMI**, **Unstable Angina**).
*   **B** - **B**leeding risk and **B**lood monitoring (**Platelet count**, **Hemoglobin**).
*   **C** - **C**ath lab use for **C**oronary interventions (**Percutaneous coronary intervention**).

To remember the Drug Interactions that increase bleeding risk: **"GASS"**
*   **G** - **Ginkgo biloba**
*   **A** - **Antiplatelets**
*   **S** - **Salicylates**
*   **S** - **Selective serotonin reuptake inhibitors / Serotonin-norepinephrine reuptake inhibitors**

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
