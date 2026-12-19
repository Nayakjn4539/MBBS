---
status: pending
tags: []
subject: Biochemistry
topic: Prostaglandins
up: 451
---
# COX - 1

### [[COX - 1|Cyclooxygenase-1]] (COX-1)

Cyclooxygenase-1 (often abbreviated as COX-1 or prostaglandin G/H synthase-1) is a crucial, constitutively expressed enzyme responsible for the conversion of [[arachidonic acid]] into biologically active [[eicosanoids]], including prostaglandins and [[thromboxanes]]. It plays a primary role in cellular "housekeeping" functions and maintains normal physiological homeostasis.

#### Enzymatic Activity and Mechanism
COX-1 is an integral membrane protein located in the [[endoplasmic reticulum]]. The synthesis of prostaglandins is initiated when phospholipase A2 releases arachidonic acid from membrane phospholipids. COX-1 then catalyzes the oxidative cyclization of this free arachidonic acid to yield prostaglandin H2 (PGH2). 

This bifunctional enzyme possesses two distinct catalytic activities:
1. **Fatty acid cyclooxygenase activity:** Requires two molecules of molecular oxygen ($O_2$) to cyclize arachidonic acid into the intermediate prostaglandin G2 (PGG2).
2. **[[Hydroperoxidases|Peroxidase]] activity:** Requires reduced glutathione to convert PGG2 into PGH2. 

PGH2 then serves as the parent molecule (precursor) for various tissue-specific prostaglandins and thromboxanes.

> [!warning] Diagram Alert
> Flowchart illustrating the conversion of membrane phospholipids to arachidonic acid via phospholipase A2, and its subsequent conversion to PGG2 and PGH2 catalyzed by the cyclooxygenase and peroxidase domains of COX-1

#### Tissue Distribution and Physiologic Role
Unlike its inducible counterpart (COX-2), COX-1 is produced constitutively in most tissues of the human body. It is especially critical in the following structures:

*   **Gastric mucosa:** Synthesizes mucosa-sparing prostaglandins (like PGE2) that protect the stomach lining from acidic damage.
*   **[[Platelets]]:** COX-1 in activated platelets produces thromboxane A2 ([[Platelet Activating Factors|TXA2]]), a potent agent that promotes platelet adhesion, [[Platelets\|platelet aggregation]], and vasoconstriction, which are critical for the formation of blood clots (thrombi).
*   **[[Kidney]]:** Regulates renal homeostasis and maintains optimal renal blood flow.
*   **Vascular endothelium:** Functions in the maintenance of healthy blood vessels.

#### Pharmacologic Inhibition of COX-1
COX-1 is a major therapeutic target for a class of drugs known as NSAIDs (NSAIDs), which include [[aspirin]], [[ibuprofen]], [[indomethacin]], and phenylbutazone.

*   **Aspirin (Acetylsalicylic acid):** Acts as an irreversible "suicide inhibitor" of the enzyme. Aspirin irreversibly acetylates a specific serine residue (Serine 530) within the active site of COX-1, permanently blocking arachidonic acid from entering. 
*   **Irreversible effect on Platelets:** Because platelets lack a nucleus, they cannot synthesize new COX-1 enzymes to replace the acetylated ones. Therefore, aspirin permanently disables thromboxane A2 synthesis for the entire lifespan of the affected platelet, explaining its powerful efficacy as an antithrombogenic agent to prevent [[Myocardial Infarction)|myocardial infarction]] and [[Stroke and Rheumatic Heart Disease|stroke]].
*   **Reversible NSAIDs:** Other drugs like ibuprofen and indomethacin inhibit COX-1 by binding non-covalently and reversibly to the active site, competing directly with arachidonic acid.

#### Adverse Effects of Systemic COX-1 Inhibition
Systemic inhibition of the housekeeping functions of COX-1 by traditional NSAIDs leads to well-documented toxicities:
*   **Gastric ulceration and [[Upper GI bleeding|gastrointestinal bleeding]]:** Due to the loss of protective, mucosa-sparing prostaglandins.
*   **Impaired blood clotting:** Arises from the decreased production of platelet thromboxane A2.
*   **Renal toxicity:** Caused by disruption of normal renal homeostasis.

#### Comparison: COX-1 vs. COX-2
While COX-1 and COX-2 have similar reaction mechanisms, they serve different physiological roles and have slight structural variations. Notably, COX-1 has an [[isoleucine]] residue at position 523, whereas COX-2 has a smaller [[valine]] residue at this site. This structural difference creates a larger side pocket in COX-2, allowing for the development of selective COX-2 inhibitors (like [[celecoxib]]) that do not block COX-1.

| Feature | COX-1 | COX-2 |
| :--- | :--- | :--- |
| **Expression** | Constitutive (constant baseline levels) | Inducible (by [[Cytokines\|cytokines]], [[Septic Shock\|endotoxin]], growth factors) |
| **Primary Function** | Physiologic "housekeeping" (gastric protection, hemostasis) | Mediates [[inflammation]], pain, and [[fever]] |
| **Location** | Gastric mucosa, platelets, kidney, vascular endothelium | Activated [[macrophages]], [[monocytes]], inflamed tissues |
| **Inhibition** | Blocked by traditional NSAIDs and aspirin | Blocked by traditional NSAIDs and selective coxibs (e.g., celecoxib) |
| **Key Active Site Residue 523** | Isoleucine | Valine |

***

**Mnemonic to remember the core functions of COX-1:**
Think of **COX-1** as the **"1st Responder for Housekeeping"**:
*   **H**eart & Hemostasis (Platelets and TXA2)
*   **O**smoregulation & Outputs (Kidney blood flow)
*   **U**lcer protection (Gastric mucosa)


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
