---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 646
---

# Choledochal Cyst

*Note: The specific detailed information regarding the pathogenesis, classification, and clinical features of Choledochal Cysts is not present in the provided sources (which only mention "Caroli's disease" and "biliary cysts" in the index). The following comprehensive notes are derived from external expert medical knowledge to fully answer your query, and you may want to independently verify this information.*


### Definition
A choledochal cyst is a rare congenital anomaly characterized by cystic dilatation of the extrahepatic and/or intrahepatic biliary tree. It is associated with a significantly increased risk of developing [[cholangiocarcinoma]] and recurrent biliary tract infections.

### Epidemiology
*   **Incidence:** Much more common in Asian populations (particularly in Japan) compared to Western populations.
*   **Sex Predilection:** Female predominance (Female to Male ratio is approximately 3:1 to 4:1).
*   **Age of Presentation:** Most commonly diagnosed in infants and young children, though up to 20% of cases are discovered in adulthood during evaluations for biliary colic or [[Acute Pancreatitis|pancreatitis]].

### Aetiopathogenesis
The exact cause is multifactorial, but the most widely accepted mechanism involves an anomalous anatomical junction:
*   **Anomalous Pancreaticobiliary Junction (APBJ):** In normal anatomy, the common bile duct and the main pancreatic duct join within the duodenal wall. In APBJ, the junction occurs outside the duodenum, forming a long common channel.
*   **Reflux Mechanism:** Because the junction is outside the sphincter of Oddi, the higher-pressure [[pancreatic juice]] refluxes into the biliary tree.
*   **Enzymatic Degradation:** The activation of pancreatic enzymes (like amylase and [[trypsin]]) within the bile duct causes severe chronic inflammation, epithelial denudation, and weakening of the bile duct wall.
*   **Dilatation:** The weakened wall undergoes progressive dilatation, leading to the formation of a choledochal cyst.

> [!warning] Diagram Alert
> Anatomical illustration showing the anomalous pancreaticobiliary junction (APBJ) with reflux of pancreatic juices causing fusiform dilatation of the common bile duct

### Todani Classification
The Todani classification system categorizes choledochal cysts into five major types based on the location and morphology of the cysts. 

| Type | Description | Frequency |
| :--- | :--- | :--- |
| **Type I** | **Fusiform or saccular dilatation** of the extrahepatic common bile duct. | Most common (80-90%) |
| **Type II** | **True diverticulum** protruding from the wall of the extrahepatic bile duct. | Rare (2%) |
| **Type III** | **Choledochocele**; cystic dilatation of the intraduodenal portion of the common bile duct. | Rare (1-5%) |
| **Type IVa** | Multiple cystic dilatations involving both **intrahepatic** and **extrahepatic** biliary ducts. | Second most common (10%) |
| **Type IVb** | Multiple cystic dilatations involving *only* the **extrahepatic** bile ducts. | Rare |
| **Type V** | **Caroli's disease**; multiple cystic dilatations of the **intrahepatic** bile ducts only. Associated with congenital hepatic fibrosis. | Rare (1%) |

### Morphology (Gross and Microscopic)
*   **Gross Appearance:** The affected duct shows fusiform or saccular enlargement. The wall is often thickened and fibrotic. The cyst may contain thick, viscid bile, sludge, or pigment gallstones.
*   **Microscopic Features:** 
    *   The cyst wall typically lacks a continuous normal mucosal lining due to chronic inflammation and enzymatic destruction.
    *   The inner surface may show scattered islands of columnar biliary epithelium or squamous metaplasia.
    *   The wall is composed of dense fibrous connective tissue with sparse smooth muscle fibres.
    *   A pronounced chronic inflammatory infiltrate (lymphocytes, plasma cells, and macrophages) is usually present in the subepithelial layers.
    *   *Dysplasia Alert:* Areas of epithelial dysplasia may be noted, which act as a precursor to cholangiocarcinoma.

### Clinical Features
Patients traditionally present with a classic triad, though all three features are present in only about 20% of patients (mostly pediatric).
*   **Classic Triad:**
    1.  **Jaundice** (Obstructive type)
    2.  **Abdominal Mass** (Palpable in the right upper quadrant)
    3.  **Pain** (Right upper quadrant or epigastric)

> **Mnemonic to remember the classic presentation:**
> **JAMP**
> **J** - **J**aundice
> **A** - **A**bdominal **M**ass
> **P** - **P**ain

*   **Adult Presentation:** Adults usually present with non-specific symptoms or complications such as recurrent cholangitis, acute pancreatitis, or biliary strictures.

### Complications
If left untreated, a choledochal cyst can lead to severe morbidities:
*   **Malignant Transformation:** The most feared complication is the development of cholangiocarcinoma (bile duct cancer). The risk increases significantly with age.
*   **Recurrent Cholangitis:** Stasis of bile promotes bacterial overgrowth and ascending cholangitis.
*   **Pancreatitis:** Due to protein plugs or stones obstructing the common channel.
*   **Stone Formation:** Bile stasis leads to the formation of pigment gallstones (calcium bilirubinate stones) within the cyst.
*   **Secondary Biliary Cirrhosis:** Prolonged biliary obstruction can lead to progressive liver damage, [[portal hypertension]], and eventual liver failure.

### Diagnosis
*   **Ultrasound (USG):** Often the first-line initial imaging modality; excellent for detecting cystic masses in the porta hepatis.
*   **MRCP (Magnetic Resonance Cholangiopancreatography):** The diagnostic gold standard. It provides high-resolution, non-invasive imaging of the entire biliary tree and the anomalous pancreaticobiliary junction.
*   **ERCP (Endoscopic Retrograde Cholangiopancreatography):** Used for therapeutic interventions and to precisely delineate the ductal anatomy.

### General Management Principles
*   **Surgical Excision:** Complete surgical excision of the cyst is mandatory due to the high risk of malignant transformation. 
*   **Reconstruction:** Biliary continuity is typically restored via a Roux-en-Y hepaticojejunostomy.
*   *Note on Type V (Caroli's disease):* May require localized liver resection (lobectomy) or, in severe bilateral cases, liver transplantation.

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
