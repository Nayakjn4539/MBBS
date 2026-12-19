---
status: pending
tags: []
subject: Pediatrics
topic: Diseases Of Gastro-Intestinal System And Liver
up: 260
---

# Cholelithiasis

### Cholelithiasis in Children

Cholelithiasis refers to the presence of gallstones within the gallbladder. While it is a common condition in adults, it is relatively uncommon during infancy and childhood. However, its incidence is notable in specific high-risk pediatric populations, particularly those with underlying hematological or metabolic conditions.

#### Etiology and Risk Factors
Unlike adult populations where cholesterol stones predominate, pediatric cholelithiasis is highly associated with specific systemic diseases. 

*   **Chronic haemolysis:** This is the most common predisposing factor in children. High turnover of red blood cells leads to excess bilirubin excretion, promoting the formation of bile pigment stones. Common associated conditions include:
    *   [[Hereditary spherocytosis]] (congenital hemolytic jaundice)
    *   Sickle-cell disease
    *   Thalassaemia
*   **Hypercholesterolaemia:** High serum cholesterol levels can precipitate stone formation.
*   **Structural Biliary Anomalies:** Conditions like choledochal cysts cause biliary stasis and recurrent cholangitis, predisposing the child to cholelithiasis and choledocholithiasis.
*   **[[Cystic fibrosis]]:** Gallstones are a recognized long-term gastrointestinal complication of cystic fibrosis, typically presenting in adolescents and older children (usually >13 years of age) due to altered bile composition and biliary stasis.

> **Mnemonic for Pediatric Gallstone Risk Factors: "4 Cs"**
> *   **C**hronic hemolysis (e.g., Spherocytosis, Sickle cell)
> *   **C**holesterol elevation (Hypercholesterolemia)
> *   **C**holedochal cysts (and other biliary tract anomalies)
> *   **C**ystic fibrosis 

#### Pathology
*   **Bile pigment stones:** These are the most common type of stones found in the pediatric age group, predominantly resulting from the precipitation of unconjugated bilirubin in children with chronic haemolysis.

#### Clinical Manifestations
Children with gallstones can present with a wide spectrum of symptoms, ranging from completely silent to acute abdominal emergencies.

*   **Asymptomatic:** Most gallstones in children are clinically silent and are often discovered incidentally during imaging for other issues. They may remain symptomless well into adult life.
*   **Symptomatic Presentation:**
    *   **Recurrent upper abdominal pain** or specific **right hypochondrial pain**.
    *   **Biliary colic:** Severe, episodic abdominal pain caused by the transient obstruction of the cystic duct.
    *   **Nausea** and **vomiting**.
    *   **[[Post-Hepatic Jaundice|Obstructive jaundice]]:** Seen in older children if a stone migrates and obstructs the common bile duct.

#### Diagnostic Evaluation
> [!warning] Diagram Alert
> ultrasonography image demonstrating gallstones with acoustic shadowing in the gallbladder

*   **[[Ultrasonography]]:** This is the most sensitive, specific, and non-invasive modality for detecting gallstones. Routine ultrasound of the gallbladder is highly recommended in high-risk patients, such as those with hereditary spherocytosis, to determine if biliary pigment stones have developed.
*   It also helps detect complications such as choledocholithiasis (stones within the biliary tree) or concurrent anomalies like a [[choledochal cyst]].

#### Management and Treatment
The management of cholelithiasis in children depends largely on whether the stones are symptomatic and the presence of underlying predisposing conditions.

| Clinical Scenario | Management Approach |
| :--- | :--- |
| **Symptomatic Pigment Stones** | Surgical intervention is required. [[Cholecystectomy]] (removal of the gallbladder) is the definitive treatment. |
| **Asymptomatic Stones in Hemolytic Anemias** | In patients with hereditary spherocytosis undergoing a [[splenectomy]] (to treat the primary hemolytic condition), the gallbladder should be evaluated. If stones are present, they should be removed concurrently during the laparotomy/surgery. |
| **Alternative Surgical Approaches** | Historically, cholecystotomy (opening the gallbladder to remove stones while leaving the organ intact) has sometimes been preferred over cholecystectomy if the gallbladder itself is not diseased. |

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
