---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 570
---

# Dubin-Johnson Syndrome

Dubin-Johnson Syndrome is a rare, benign, autosomal recessive disorder of [[bilirubin metabolism]] characterized by chronic conjugated hyperbilirubinemia. It typically presents in childhood or adult life and is primarily caused by a selective defect in the biliary excretion of conjugated bilirubin and other organic anions. 

#### Pathophysiology and Biochemical Defect
The fundamental biochemical defect lies in the transport mechanism that secretes [[Conjugated Billirubin#Conjugated Bilirubin|conjugated bilirubin]] from the hepatocytes into the bile canaliculi. 
* **Genetic Mutation:** The disorder is caused by mutations in the gene encoding the MRP-2 protein (Multidrug Resistance-associated Protein 2). 
* **Alternative Name:** This protein is also referred to as cMOAT (canalicular multispecific organic anion transporter).
* **Mechanism:** Under normal physiological conditions, MRP-2 uses ATP to actively pump conjugated bilirubin and various other organic anions into the [[bile]]. When this transporter is defective, conjugated bilirubin cannot exit the liver via the biliary system and instead regurgitates back into the bloodstream, leading to conjugated hyperbilirubinemia.

> [!warning] Diagram Alert
> flowchart showing the defective excretion of conjugated bilirubin via mrp-2 transporter into the bile canaliculus resulting in regurgitation into the bloodstream

#### Gross and Histological Findings
A cardinal and highly distinctive feature of Dubin-Johnson Syndrome is the gross and microscopic appearance of the liver:
* **"Black Liver Jaundice":** The liver takes on a dark brown to grossly black appearance.
* **Microscopic Deposition:** This discoloration is due to the accumulation of a dark, coarsely granular, melanin-like pigment within the [[lysosomes]] of centrilobular hepatocytes. 
* **Origin of Pigment:** The pigment is believed to be an epinephrine metabolite (or a derivative of other catecholamines) that fails to be excreted properly through the defective canalicular transport system.

#### Clinical Features
* **Asymptomatic Jaundice:** Patients are generally asymptomatic except for the presence of mild, chronic [[jaundice]]. 
* **Benign Course:** It is a harmless condition requiring no specific treatment, and it does not progress to hepatic fibrosis or cirrhosis.

#### Laboratory Diagnosis
Diagnostic workups highlight the obstructive-like pattern of bilirubin accumulation without actual biliary tract obstruction:
* **Bilirubin Profile:** Elevated total [[Bilirubin|serum bilirubin]] (usually in the range of 2-5 mg/dL), predominantly consisting of conjugated bilirubin (Direct Vanden Bergh reaction is positive).
* **Liver Enzymes:** Liver function tests, including alanine aminotransferase (ALT), aspartate aminotransferase (AST), and [[alkaline phosphatase]] (ALP), are remarkably normal.
* **Urine Findings:** Since conjugated bilirubin is water-soluble, it is readily filtered by the kidneys, resulting in bilirubinuria (presence of bilirubin in urine). 

#### The Bromsulfophthalein (BSP) Retention Test
The Bromsulfophthalein test (BSP test) is classically used to demonstrate the excretory defect in Dubin-Johnson Syndrome:
1. **Normal Response:** When 250 mg of the dye BSP is injected intravenously, it is taken up by the liver, conjugated, and excreted. By 45 minutes, only 5% of the dye remains in the blood, and by 2 hours, it drops to 2%.
2. **Dubin-Johnson Response:** The hepatocytes take up the BSP normally, so the blood level drops initially at 45 minutes. However, because of the excretory defect at the canalicular membrane, the conjugated BSP regurgitates back into the plasma. Consequently, the serum BSP concentration shows a **secondary peak** at 2 hours, resulting in a higher concentration than the 45-minute value.

#### Differential Diagnosis: Dubin-Johnson vs. Rotor Syndrome
Both disorders cause benign conjugated hyperbilirubinemia, but they possess distinct biochemical and clinical differences.

| Feature | Dubin-Johnson Syndrome | [[Rotor Syndrome]] |
| :--- | :--- | :--- |
| **Genetic Defect** | Mutation in **MRP-2** (ABCC2 gene) | Mutation in **OATP1B1** and **OATP1B3** (SLCO1B1/SLCO1B3 genes) |
| **Primary Mechanism** | Defective biliary *excretion* of bilirubin | Defective *reuptake* of conjugated bilirubin pumped into portal circulation |
| **Liver Appearance** | Dark/Black ("Black Liver") | Normal color |
| **Hepatic Pigment** | Present (melanin-like/catecholamine metabolites) | Absent |
| **BSP Test** | Secondary rise in plasma BSP at 2 hours | Delayed clearance, but NO secondary peak |

#### Mnemonics for Dubin-Johnson Syndrome

**"D-J causes B-L-A-C-K"**
* **D** - **D**irect bilirubinemia (Conjugated)
* **J** - **J**aundice
* **B** - **B**lack Liver
* **L** - **L**ysosomal pigment accumulation
* **A** - **A**BCC2 gene mutation (codes for MRP-2)
* **C** - **C**atecholamine (Epinephrine) metabolite pigment
* **K** - **K**idnapped bilirubin (regurgitates to blood)

**"Dubin-Johnson = Dark Liver"** 
*(Helps to easily distinguish it from Rotor Syndrome which has a normal liver).*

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
