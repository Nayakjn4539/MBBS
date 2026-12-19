---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Gall Bladder
up: 338
---


# Extrahepatic Biliary Atresia (EHBA)

**Extrahepatic Biliary Atresia** is a progressive fibro-inflammatory cholangiopathy affecting the intra- and extrahepatic biliary tree, resulting in obstruction of bile flow, cholestasis, and eventual biliary cirrhosis. It is the most common indication for liver transplantation in the pediatric population.

### Classification
The anatomical classification (Japanese & Anglo-Saxon classification) is based on the site of atresia/obstruction.

> [!warning] Diagram Alert
> schematic drawing showing the three types of biliary atresia. Type 1 showing distal block, Type 2 showing block at common hepatic duct, and Type 3 showing obliteration of ducts right up to the porta hepatis

| Type | Description | Patency |
| :--- | :--- | :--- |
| **Type I** | Atresia restricted to the Common Bile Duct (CBD). | Patent proximal ducts (Common Hepatic Duct). "Correctable". |
| **Type II** | Atresia of the Common Hepatic Duct (CHD). | Cystic duct often involved. |
| **Type III** | Atresia of Right and Left Hepatic Ducts and the entire extrahepatic biliary tree. | No patent extrahepatic ducts. This is the **most common** form (>90%). "Uncorrectable" (traditionally). |

### Associated Anomalies
Approximately 10-20% of infants with biliary atresia have associated congenital malformations, often referred to as the Biliary Atresia Splenic Malformation (BASM) syndrome.

*   **Cardiac lesions** (e.g., [[Ventricular Septal Defect]])
*   **Polysplenia** (multiple small spleens) or Asplenia
*   **Situs Inversus** (abdominal organs on opposite side)
*   **Pre-duodenal portal vein**
*   **Absent vena cava** (Inferior Vena Cava interruption)

**Mnemonic for Associations:**
"**B**ad **B**iliary **T**ree"
*   **B**ad Heart (Cardiac anomalies)
*   **B**lood vessel anomalies (Absent IVC, Pre-duodenal portal vein)
*   **T**urned organs (Situs inversus)

### Clinical Features
*   **Jaundice:** Progressive conjugated hyperbilirubinemia. Starts as physiological jaundice but persists beyond 2 weeks.
*   **Stool Color:** Pale, clay-colored, or acholic stools (due to absence of stercobilinogen).
*   **Urine:** Dark high-colored urine.
*   **Hepatomegaly:** Firm liver (develops early).
*   **Failure to thrive:** Due to malabsorption of fats and fat-soluble vitamins.

### Diagnosis and Investigation
Early diagnosis is critical as surgical success correlates with age.

1.  **Ultrasound Abdomen:**
    *   To rule out other causes of cholestasis like [[choledochal cyst]].
    *   **Triangular Cord Sign:** An echogenic density just cranial to the portal vein bifurcation, representing the fibrotic ductal remnant.
    *   Absent or small gallbladder (ghost gallbladder).
2.  **HIDA Scan (Hepatobiliary Iminodiacetic Acid):**
    *   Good hepatic uptake but **no excretion** of tracer into the intestine even on delayed images (24 hours).
    *   Differentiation from neonatal hepatitis (which usually shows some excretion).
3.  **Liver Biopsy:**
    *   Shows bile duct proliferation, bile plugs, and portal fibrosis.
4.  **Intraoperative Cholangiogram:**
    *   The gold standard for definitive diagnosis. Done if the diagnosis remains unclear. Demonstrates failure of dye to enter the duodenum or ascend into the liver.

### Management

#### 1. Surgical Management (First Line)
The primary treatment is the **Kasai Portoenterostomy**.

*   **Principle:** Since the extrahepatic ducts are fibrosed, the aim is to establish bile drainage by connecting the bowel directly to the porta hepatis, where microscopic patent bile ductules may still exist.
*   **Technique:**
    *   The fibrotic biliary remnant is excised.
    *   A loop of jejunum (Roux-en-Y loop) is anastomosed to the transected surface of the liver at the porta hepatis.
*   **Timing:** Crucial. Best results are achieved if surgery is performed **before 60 days (8 weeks)** of life. Success rates drop significantly after 90 days due to irreversible liver damage.

> [!warning] Diagram Alert
> Drawing of Kasai Procedure showing a Roux-en-Y loop of jejunum attached directly to the base of the liver at the porta hepatis

#### 2. Liver Transplantation
This is the definitive treatment for patients who do not respond to the Kasai procedure or present with decompensated cirrhosis.

*   **Indications:**
    *   Late presentation (>3-4 months) with established cirrhosis.
    *   Failed Kasai procedure (no bile flow).
    *   Progressive liver failure despite initial bile flow (seen in 20-40% of cases).
    *   Recurrent cholangitis or severe [[portal hypertension]].

### Prognosis and Complications
Even after a successful Kasai operation, the disease process in the liver may continue.
*   **Cholangitis:** Bacterial infection of the biliary tree (ascending from the gut).
*   **Portal Hypertension:** Variceal bleeding.
*   **Nutritional Deficiencies:** Fat-soluble vitamins (A, D, E, K).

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
