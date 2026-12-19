---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 713
---

# Clopidogrel

Clopidogrel is a widely used antiplatelet agent belonging to the class of thienopyridines. Although often discussed alongside anticoagulants in the management of thrombotic disorders, it strictly acts by inhibiting [[Platelets|platelet aggregation]]. 

#### **Mechanism of Action**
* **Prodrug Activation:** Clopidogrel is administered as an inactive prodrug that requires enzymatic conversion in the liver to become pharmacologically active.
* **Receptor Blockade:** The active metabolite irreversibly binds to the P2Y12 receptor on the platelet membrane. 
* **Effect:** By blocking this receptor, it functions as an ADP antagonist, preventing adenosine diphosphate (Adenosine Diphosphate) from binding and subsequently inhibiting platelet aggregation.

> [!warning] Diagram Alert
> flowchart showing clopidogrel metabolism in the liver via CYP2C19 into its active metabolite and its subsequent irreversible binding to the P2Y12 receptor on platelets

#### **Pharmacokinetics and Pharmacogenomics**
The effectiveness of clopidogrel is highly dependent on hepatic metabolism, making it a classic example of the clinical importance of [[Irinotecan#Pharmacogenomics|pharmacogenomics]].
* **Activation Pathway:** The prodrug is bioactivated primarily by the hepatic cytochrome P450 system, specifically the CYP2C19 isoenzyme.
* **Genetic Polymorphism:** There is significant variability in drug response due to genetic variants of the CYP2C19 gene. 
* **Poor Metabolizers:** Individuals carrying the loss-of-function CYP2C192 allele are "poor metabolizers". They fail to adequately bioactivate the drug, leading to a failure to inhibit platelet function.
* **Clinical Consequence:** Poor metabolizers treated with clopidogrel are at a significantly increased risk for adverse cardiovascular events, notably stent thrombosis. Genotype-guided prescribing strategies have shown fewer bleeding events and better outcomes compared to standard care.

#### **Clinical Indications**
Clopidogrel is a cornerstone therapy in cardiovascular medicine.
* **Stable Ischemic Heart Disease and Angina:** Used as a daily prophylactic agent, particularly in patients where [[aspirin]] is not tolerated.
* **Acute Coronary Syndrome (ACS):** Used to prevent further thrombotic occlusion.
* **Secondary Prevention:** Reduces the incidence of [[Myocardial Infarction)|myocardial infarction]], [[Stroke and Rheumatic Heart Disease|stroke]], and vascular death in high-risk populations.

#### **Adverse Effects**
* **Bleeding:** The most significant risk, ranging from minor bruising to life-threatening gastrointestinal hemorrhage or intracranial hemorrhage.
* **[[Neutropenia]]:** While earlier drugs in this class like [[ticlopidine]] were notorious for causing severe neutropenia presenting with fever and mouth ulcers, clopidogrel is much safer and rarely causes this complication. 

#### **Important Drug Interactions**

| Interacting Drug | Mechanism of Interaction | Clinical Consequence |
| :--- | :--- | :--- |
| **[[Omeprazole]]** | Acts as a potent CYP2C19 inhibitor | Blocks the hepatic bioactivation of clopidogrel, leading to decreased antiplatelet efficacy and increased risk of myocardial infarction. |

#### **Mnemonic for Clopidogrel**
To remember the highest-yield exam points for Clopidogrel, think **CLOPID**:
* **C** - **CYP2C19** dependent activation
* **L** - Lowers risk of **stroke** and **myocardial infarction**
* **O** - **Omeprazole** interaction (decreases efficacy)
* **P** - **Prodrug** / **P2Y12 receptor** blocker
* **I** - **Irreversible** binding to platelets
* **D** - Don't use blindly in poor metabolizers (**CYP2C19*2 allele**)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
