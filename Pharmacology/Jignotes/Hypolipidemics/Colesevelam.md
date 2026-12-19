---
status: pending
tags: []
subject: Pharmacology
topic: Hypolipidemics
up: 742
---

# Colesevelam

**Drug Class:** Bile acid binding resins / [[Bile acid sequestrants]] 

#### Mechanism of Action
* Acts locally within the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] by binding negatively charged [[bile acids]] and [[bile salts]].
* Prevents the [[enterohepatic circulation]] and reabsorption of bile acids back into the liver.
* The depletion of the hepatic bile acid pool forces the liver to utilize stored [[cholesterol]] to synthesize new bile acids.
* This process upregulates the expression of hepatic LDL receptors, thereby enhancing the clearance of [[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]] from the systemic circulation, leading to a net decrease in LDL cholesterol.

> [!warning] Diagram Alert
> Flowchart showing the mechanism of action of colesevelam, starting from binding bile acids in the gut lumen, blocking enterohepatic circulation, to the eventual upregulation of hepatic LDL receptors and clearance of LDL cholesterol

#### Clinical Indications
* **[[Hypercholesterolemia]]:** Approved for the treatment of elevated LDL cholesterol (often utilized as an add-on therapy to statins).
* **[[Type 2 Diabetes Mellitus]]:** Uniquely approved as an adjunct to diet and exercise to improve glycemic control. In clinical trials, it has been shown to reduce HbA1c by approximately 0.5% when added to regimens containing [[Anti-Diabetic Drugs|metformin]], [[sulfonylureas]], or [[insulin]].

#### Pharmacokinetics and Safety Profile
* **Systemic Absorption:** It is not systemically absorbed and acts entirely within the gut lumen.
* **Organ Impairment:** Safe for use in compromised patients; there are no contraindications in patients with renal disease or [[Chronic Liver Disease|liver disease]].
* **Pregnancy:** Classified as a Pregnancy Category B drug, making it a safer option for managing [[Hyperlipidemia|dyslipidemia]] in pregnant women compared to statins.

#### Adverse Effects
* **Gastrointestinal Upset:** Can cause [[constipation]], dyspepsia, flatulence, and abdominal bloating. However, it is notable for causing the *least* GI side effects compared to older bile acid binding resins like [[cholestyramine]] and [[colestipol]].
* **[[Hypertriglyceridemia]]:** Like other medications in this class, it has an inherent tendency to increase plasma triglycerides. 

#### Precautions and Contraindications
* Must be used with extreme caution in patients with baseline plasma triglycerides > 200 mg/dL due to the risk of significantly exacerbating hypertriglyceridemia, which carries a subsequent risk of [[acute pancreatitis]].

#### Drug Interactions
While it has the lowest rate of drug interactions among the bile acid sequestrants, Colesevelam can still physically bind to and interfere with the intestinal absorption of several co-administered medications and nutrients. It is known to decrease the absorption of:
* [[Phenytoin]]
* Warfarin
* Verapamil
* Glyburide
* Levothyroxine (l-thyroxine)
* Ethinyl estradiol
* [[Vitamins#Fat-Soluble Vitamins|Fat-soluble vitamins]] (Vitamins A, D, E, K)

#### Quick Review Table

| Feature | Description |
| :--- | :--- |
| **Drug Class** | Bile acid sequestrant |
| **Primary Lipid Effect** | Decreases LDL cholesterol |
| **Secondary Benefit** | Decreases HbA1c in Type 2 Diabetes Mellitus |
| **Major Risk** | Increases plasma triglycerides |
| **Pregnancy Category** | Pregnancy Category B |
| **Tolerability** | *Least* GI upset and fewest interactions among its class |

#### Mnemonic
To easily recall the high-yield features of **COLESEVELAM**, remember **COLE**:
* **C**holesterol lowering (Significantly decreases LDL cholesterol)
* **O**ral hypoglycemic benefit (Lowers HbA1c in Type 2 Diabetes Mellitus)
* **L**east GI upset (Best tolerated among the bile acid sequestrants)
* **E**levates [[triglycerides]] (Use with caution if baseline > 200 mg/dL)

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
