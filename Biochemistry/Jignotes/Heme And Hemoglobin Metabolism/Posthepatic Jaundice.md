---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 567
---


# Posthepatic Jaundice ([[Post-Hepatic Jaundice|Obstructive Jaundice]])

Posthepatic jaundice, also widely known as obstructive jaundice or regurgitation jaundice, is a clinical condition caused by an obstruction in the biliary tree that prevents the normal excretion of [[Conjugated Billirubin#Conjugated Bilirubin|conjugated bilirubin]] from the liver into the intestinal tract. Because the bile cannot reach the intestines, the conjugated pigment regurgitates back into the systemic circulation, causing a distinct set of clinical and biochemical manifestations.

### Etiology
The obstruction can occur anywhere in the extrahepatic biliary system. Major causes include:
*   **Gallstones** (biliary calculus) lodging in the common bile duct.
*   **Carcinoma of the head of the pancreas**, which physically compresses the bile duct.
*   **Tumors of the bile duct** (cholangiocarcinoma).
*   **Enlarged lymph glands** in the porta hepatis.
*   **Biliary stricture**.

> **Mnemonic for Causes:** Think of the word **GALL** to remember why bile can't flow:
> **G**allstones
> **A**denocarcinoma (head of pancreas)
> **L**ymph node enlargement (at porta hepatis)
> **L**esions/strictures of the biliary tract

### Pathophysiology
1. **Normal Conjugation, Blocked Excretion:** The liver properly takes up [[Bilirubin Metabolism|unconjugated bilirubin]] and conjugates it with [[glucuronic acid]] to form conjugated bilirubin. 
2. **Regurgitation:** Due to the physical blockage of the bile ducts, the conjugated bilirubin cannot be excreted into the duodenum. The built-up pressure causes the water-soluble conjugated bilirubin to leak (regurgitate) back into the hepatic veins, lymphatics, and eventually the systemic blood circulation.
3. **Renal Excretion:** Because conjugated bilirubin is water-soluble, it readily passes through the glomerular filter of the kidneys and is excreted in the urine, leading to dark, tea-colored urine (choluric jaundice).
4. **Intestinal Deprivation:** Since bile pigments do not reach the intestines, intestinal bacteria cannot convert bilirubin into urobilinogen or stercobilinogen. This deprives the feces of its normal brown pigment, resulting in pale, clay-colored stools.

> [!warning] Diagram Alert
> Flowchart illustrating the blockage of the common bile duct, the regurgitation of conjugated bilirubin into the systemic circulation, and the resultant lack of stercobilinogen in the intestines

### Clinical Features
*   **Jaundice:** Yellowish discoloration of the sclera, skin, and mucous membranes due to hyperbilirubinemia.
*   **Dark Urine:** The urine becomes dark upon standing due to the presence of conjugated bilirubin.
*   **Pale / Clay-Colored Stools:** Feces lack the normal brown pigment (stercobilin) due to the absence of bilirubin reaching the gut.
*   **[[Bile Salts|Steatorrhea]]:** The absence of bile salts in the intestine impairs fat emulsification, digestion, and absorption, resulting in bulky, foul-smelling, fat-rich stools.
*   **Gastrointestinal Pain & Nausea:** Often present, especially if caused by gallstones or a tumor.

### Biochemical and Laboratory Findings

Laboratory tests are crucial for differentiating posthepatic jaundice from hemolytic jaundice and hepatocellular jaundice. 

#### Blood / Serum Markers
*   **Serum Bilirubin:** Marked elevation of total bilirubin, with the predominant increase being conjugated bilirubin (direct hyperbilirubinemia).
*   **[[Van den Bergh test]]:** **Direct positive**. The water-soluble conjugated bilirubin reacts immediately with the diazo reagent without the need for alcohol.
*   **[[Alkaline phosphatase]] (ALP):** Markedly elevated (often 10 to 12 times normal, >35 KA units%). The biliary obstruction induces the synthesis of ALP by the biliary tract epithelial cells, which then regurgitates into the blood.
*   **[[Gamma-glutamyl transferase]] (GGT) and 5'-Nucleotidase:** Markedly increased. These are excellent markers to confirm that the elevated ALP is of hepatobiliary origin (and not from bone).
*   **Transaminases ([[Alanine transaminase|ALT]] & [[Aspartate transaminase|AST]]):** Only marginally or mildly elevated (usually do not exceed 300 IU/L), as the primary issue is not severe hepatocellular necrosis.
*   **Serum Cholesterol:** Elevated. Total blood cholesterol increases due to the retention of cholesterol that is normally excreted in the bile. 
*   **[[Abnormalities of Coagulation|Prothrombin Time]] (PT):** Prolonged. The lack of intestinal bile salts causes malabsorption of fat-soluble vitamins, including [[Vitamin K]]. This impairs the synthesis of Vitamin K-dependent clotting factors. **Crucial diagnostic feature:** The prolonged PT quickly normalizes after parenteral (intramuscular/intravenous) injection of Vitamin K, distinguishing it from severe liver disease.

#### Urine and Feces Findings

| Parameter | Finding in Posthepatic Jaundice | Biochemical Reason |
| :--- | :--- | :--- |
| **Urine Conjugated Bilirubin** | **Present (+++)** | Regurgitated water-soluble conjugated bilirubin is filtered by the kidneys. |
| **Urine Bile Salts** | **Present (++)** | Biliary obstruction causes bile salts to back up into the blood and spill into the urine (detected by Hay's test). |
| **Urine Urobilinogen** | **Absent** | No bilirubin reaches the gut; therefore, no urobilinogen is formed to be reabsorbed into the blood and excreted in urine. |
| **Fecal Stercobilinogen** | **Trace to Absent** | Lack of bilirubin in the intestine prevents the formation of stercobilin, resulting in clay-colored stools. |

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
