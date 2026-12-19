---
status: pending
tags: []
subject: Pharmacology
topic: Coagulation
up: 673
---

# Fibrinogen

### Role of Fibrinogen in Normal Haemostasis and Coagulation

Fibrinogen (also known as Coagulation Factor I) is a critical soluble plasma glycoprotein involved in the final common pathway of the coagulation cascade. 

*   **Primary Haemostasis:** Haemostasis is initiated by the formation of a temporary haemostatic plug composed of [[platelets]] at the site of blood vessel injury.
*   **Secondary Haemostasis:** To stabilize this fragile plug, the blood coagulation cascade is activated. The ultimate goal of this cascade is the generation of the enzyme [[Direct Thrombin Inhibitors|thrombin]].
*   **Conversion to Fibrin:** Thrombin acts directly on soluble fibrinogen, cleaving it and converting it into insoluble [[Coagulation Cascade)|fibrin]] monomers. These monomers polymerize and undergo cross-linking to reinforce the platelet plug with a stable fibrin meshwork, forming a solid thrombus.

> [!warning] Diagram Alert
> Flowchart illustrating the conversion of fibrinogen to fibrin by thrombin, stabilization of the platelet plug, and subsequent degradation by plasmin

### Fibrinolysis (Clot Dissolution)

Once tissue repair is complete, the blood clot must be removed to restore normal blood flow. This is mediated by the fibrinolytic system. 
*   **Activation:** Plasminogen, which circulates in the [[Blood|blood plasma]] and binds to fibrin within the thrombus, is activated into the active serine protease [[Fibrinolytics\|plasmin]].
*   **Mechanism:** This activation is primarily driven by tissue plasminogen activator (t-PA) released by the vascular endothelium. 
*   **Degradation:** Plasmin selectively digests the fibrin meshwork, dissolving the blood clot.

### Therapeutic Uses of Fibrinogen

The fibrinogen fraction extracted from pooled human plasma is utilized as a specific therapeutic agent to control severe bleeding in patients lacking adequate intrinsic fibrinogen or related clotting factors.

**Clinical Indications**
*   [[Genetic Counseling and Screening|Haemophilia]]
*   Antihaemophilic globulin (AHG) deficiency
*   Acute afibrinogenemic states

**Administration and Dosage**
*   **Route:** Administered via intravenous infusion.
*   **Standard Dose:** 0.5 g infused intravenously.
*   **Commercial Preparation:** Available as *FIBRINAL* (0.5 g/bottle for IV infusion).

### Pharmacological Summary Table

| Parameter | Details |
| :--- | :--- |
| **Source of Drug** | Fractionated human plasma |
| **Endogenous Function** | Precursor to insoluble fibrin; essential for thrombus formation |
| **Activating Enzyme** | Thrombin |
| **Degrading Enzyme**| Plasmin |
| **Route of Administration** | Intravenous infusion |
| **Standard Therapeutic Dose**| 0.5 g |

**Mnemonic to remember the clinical indications for Fibrinogen Therapy:**
**"HAA!"** (As in stopping bleeding with a sudden halt!)
*   **H** - Haemophilia
*   **A** - Antihaemophilic globulin deficiency
*   **A** - Acute afibrinogenemic states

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
