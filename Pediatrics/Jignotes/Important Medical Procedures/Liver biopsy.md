---
status: pending
tags: []
subject: Pediatrics
topic: Important Medical Procedures
up: 580
---

# Liver biopsy

### Indications for Liver Biopsy

A liver biopsy is an essential diagnostic and prognostic tool used to evaluate hepatic histology and manage various liver conditions in children. The primary indications include:
*   **Diagnosis of parenchymal liver disease**: Used to definitively diagnose conditions such as neonatal hepatitis, Indian childhood cirrhosis, or suspected metabolic liver disease. 
*   **Evaluation of abnormal investigations**: To understand the underlying cause of persistently abnormal [[liver function tests]] or to determine the etiology of focal or diffuse abnormalities identified on hepatic imaging studies.
*   **Prognostic assessment**: To assess the severity and prognosis of known [[Chronic Liver Disease|liver disease]], such as [[extrahepatic biliary atresia]], [[autoimmune hepatitis]], and chronic viral hepatitis. 
*   **Monitoring therapy**: To evaluate the response to specific therapeutic interventions or to monitor the adverse effects of hepatotoxic drugs.
*   **Treatment planning**: To develop a tailored treatment plan based on the precise histological findings.

### Analysis of the Biopsy Specimen

The procured liver tissue provides vital information that cannot be obtained through non-invasive means. The sample is analyzed for:
*   **Histology**: Light and electron microscopy to assess tissue architecture, giant cell transformation, [[fibrosis]], and cellular infiltrates.
*   **Microbiology**: Material can be sent for bacterial culture, viral culture, and fungal culture.
*   **Biochemical and Enzymatic assays**: Analysis of [[Enzyme regulation|enzyme activity]] and chemical content (e.g., metal content like copper in suspected [[Wilson's disease]] or Indian childhood cirrhosis).

### Contraindications

A liver biopsy carries a slight but definite morbidity and mortality risk. Patient selection must carefully consider the following contraindications:

**Absolute Contraindications:**
*   Severe [[Clotting Factors|coagulopathy]]: Specifically, a platelet count less than 60,000/μL or a prolonged [[Abnormalities of Coagulation|prothrombin time]] with an international normalized ratio (INR) > 1.5.
*   Inability to remain still (with or without [[sedation]]).

**Relative Contraindications:**
*   Severe [[Definition and Classification of Anemia|anemia]].
*   [[Peritonitis]].
*   Marked [[ascites]].
*   High-grade biliary obstruction.
*   Subphrenic infection or right pleural infection / [[pleural effusion]].

### Pre-Procedure Preparation

*   **Coagulation screening**: A complete coagulation profile and blood crossmatch must be performed prior to the procedure. Any clotting abnormalities must be corrected.
*   **Fasting**: The child must be fasting for 4 to 6 hours before the procedure.
*   **Vascular access**: Secure a reliable intravenous line.
*   **Baseline measurements**: The abdominal girth should be measured at the umbilicus while the patient is supine to allow for subsequent post-operative comparisons. 
*   **Anesthesia and Sedation**: The procedure is highly operator-dependent and is typically performed by skilled personnel. Depending on the child's age and cooperation, it is conducted under general anaesthesia or adequate sedation with continuous monitoring of vital signs.

### Procedure and Technique

> [!warning] Diagram Alert
> Illustration of the anatomical landmarks and needle insertion angle for a right lateral transthoracic percutaneous liver biopsy

While a liver biopsy can be performed via the transjugular venous route (preferred in patients with severe coagulopathy), laparoscopically, or via wedge resection during a [[Septic Abortion#Laparotomy|laparotomy]], the most common approach is the percutaneous liver biopsy. 

**Steps for Percutaneous Liver Biopsy:**
1.  **Guidance**: It is ideally performed as an ultrasound-guided biopsy to visualize the liver/target lesions and decrease the risk of complications.
2.  **Positioning and Landmarks**: The child lies supine. The lower border of liver dullness is localized via palpation or percussion, and the position is marked on the midclavicular line. 
3.  **Approach**: If the liver is palpable, a subcostal approach can be used. Otherwise, the standard right lateral transthoracic approach is utilized (needle insertion in the 10th intercostal space at the midaxillary line).
4.  **Local Anesthesia**: Administer local anesthesia at the marked intercostal site just above the border of the lower rib (to avoid injuring the neurovascular bundle).
5.  **Biopsy Extraction**: A spring-loaded semiautomatic biopsy gun (18-gauge for infants, 16-gauge for older children) is used. The needle is inserted horizontally until a 'give way' sensation is felt upon piercing the liver capsule.
6.  **Confirmation**: The needle tip should rest just beyond the capsule and move synchronously with patient respiration.
7.  **Firing**: The gun is fired, and the needle is swiftly withdrawn.
8.  **Specimen Handling**: The tissue sample is immediately transferred to a vial containing formalin for histopathology or other appropriate mediums for specialized testing.
9.  **Post-Procedure Care**: The puncture site is sealed with tincture iodine, and a pressure dressing is applied to establish [[hemostasis]]. 

### Post-Procedure Monitoring

The child requires rigorous monitoring for 6 to 8 hours post-biopsy. Clinicians must watch for signs of internal bleeding or complications, which include:
*   [[Tachycardia]]
*   Tachypnea
*   Hypotension
*   An unexplained increase in abdominal girth
*   Excessive [[Chronic abdominal pain|abdominal pain]].

### Complications

*Mnemonic to remember the major complications of Liver Biopsy: **The 3 H's and 3 P's***
*   **H**emorrhage (intra-abdominal hemorrhage)
*   **H**emothorax
*   **H**emobilia
*   **P**neumothorax
*   **P**eritonitis (biliary peritonitis)
*   **P**erforation (gallbladder perforation or intestinal perforation)

Other rare complications include hepatic laceration and the development of an iatrogenic arteriovenous fistula.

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
