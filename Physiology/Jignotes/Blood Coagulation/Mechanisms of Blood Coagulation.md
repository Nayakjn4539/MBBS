---
status: pending
tags: []
subject: Physiology
topic: Blood Coagulation
up: 470
---

# Mechanisms of Blood Coagulation

### Blood Coagulation Mechanisms

[[Coagulation]] of blood is a vital physiological process for definitive [[hemostasis]] to seal a vascular injury and prevent hemorrhage. It is achieved through a sequential activation of [[clotting factors]], which are coagulation proteins normally present in their inactive form in the [[Blood|blood plasma]]. 

The process of blood coagulation can be broadly divided into three major stages:
1. **Stage 1:** Formation of activated [[Coagulation Cascade)|Factor X]] (Factor Xa) via the [[Hemostasis#Intrinsic Pathway|intrinsic pathway]] or [[Coagulation Cascade)\|extrinsic pathway]].
2. **Stage 2:** Conversion of prothrombin (Factor II) to [[Direct Thrombin Inhibitors|thrombin]] (Factor IIa).
3. **Stage 3:** Conversion of [[fibrinogen]] (Factor I) to fibrin.

> [!warning] Diagram Alert
> flowchart showing the intrinsic, extrinsic, and common pathways of the blood coagulation cascade

#### The Intrinsic Pathway
The intrinsic system of blood coagulation is initiated entirely by components normally present within the blood.
* **Initiation:** It begins when blood is exposed to negatively charged surfaces, such as exposed collagen, following damage to the vascular endothelium.
* **Activation sequence:** The contact with exposed collagen activates Factor XII into Factor XIIa.
* **Cascade progression:** Factor XIIa activates Factor XI to Factor XIa, in a reaction involving high-molecular-weight kininogen and kallikrein. 
* Factor XIa then activates Factor IX into Factor IXa.
* **Final Step of Intrinsic Pathway:** Factor IXa, working together with activated Factor VIIIa, calcium ions ($Ca^{2+}$), and platelet phospholipids, activates Factor X into Factor Xa.

#### The Extrinsic Pathway
The extrinsic pathway is initiated by factors outside the vascular system and acts as a rapid response mechanism.
* **Initiation:** Tissue injury causes the release of tissue factor, also known as tissue thromboplastin, into the blood.
* **Activation sequence:** Tissue thromboplastin activates Factor VII into Factor VIIa.
* **Final Step of Extrinsic Pathway:** The Factor VIIa and tissue factor complex, in the presence of calcium ions, directly activates Factor X into Factor Xa.

#### The [[Hemostasis#Common Pathway|Common Pathway]]
Both the intrinsic and extrinsic mechanisms converge at the activation of Factor X, forming the common pathway.
* **Prothrombin Activation:** Activated Factor X (Factor Xa) combines with Factor Va, calcium ions, and platelet phospholipids to form the prothrombin activator complex. This complex catalyzes the conversion of the circulating precursor prothrombin into the active serine protease called thrombin.
* **Fibrin Formation:** Thrombin converts soluble fibrinogen (Factor I) into insoluble fibrin monomers.
* **Clot Stabilization:** The initial fibrin forms a loose mesh of interlacing strands. Thrombin also activates Factor XIII (Fibrin stabilizing factor) into Factor XIIIa. Factor XIIIa, in the presence of calcium ions, catalyzes the formation of covalent cross-linkages between fibrin monomers, converting the loose mesh into a dense, tight, and stable blood clot.

#### [[Vitamin K]]-Dependent Clotting Factors
Several clotting factors require Vitamin K for their synthesis in the liver.
* These include **Factor II (Prothrombin)**, **Factor VII**, **Factor IX**, and **Factor X**, along with the anticoagulant proteins **[[Protein C]]** and **[[Protein S]]**.
* *Mnemonic:* **1972** (Factor **10**, **9**, **7**, **2**) is an easy way to remember the major Vitamin K dependent factors!

### Laboratory Tests for Coagulation Pathways
Different clinical tests evaluate the integrity of specific parts of the coagulation cascade:

| Test | Pathway Evaluated | Associated Factors Evaluated |
| :--- | :--- | :--- |
| **[[Activated Partial Thromboplastin Time\|Activated Partial Thromboplastin Time]] (APTT)** | Intrinsic pathway and common pathway | Factors XII, XI, IX, VIII, X, V, II, I |
| **[[Abnormalities of Coagulation\|Prothrombin Time]] (PT)** | Extrinsic pathway and common pathway | Factors VII, X, V, II, I |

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
