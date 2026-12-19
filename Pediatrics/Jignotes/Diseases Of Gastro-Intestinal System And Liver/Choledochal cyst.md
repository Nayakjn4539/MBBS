---
status: pending
tags: []
subject: Pediatrics
topic: Diseases Of Gastro-Intestinal System And Liver
up: 261
---

# Choledochal Cyst

A choledochal cyst is a congenital anomaly of the bile ducts characterized by abnormal, permanent cystic dilatations of the extrahepatic biliary tree, the intrahepatic biliary radicles, or both. 

### Epidemiology
* **Gender:** More prevalent in females, with a female-to-male ratio of approximately 3:1 to 4:1.
* **Ethnicity:** Most common in persons of Asian ancestry, particularly those of Japanese origin.
* **Age at Presentation:** Approximately 70% of pediatric patients present with signs or symptoms before the age of 10 years. 

### Etiopathogenesis
The exact etiology is unknown, but the widely accepted mechanism is the **"Common Channel Theory"**. 
* There is an abnormal anatomical arrangement of the pancreaticobiliary junction, located high above the muscle in the duodenal wall.
* This anomalous junction allows for the free-flow reflux of [[pancreatic juice]] into the common bile duct.
* During fetal development, the digestive enzymes in the pancreatic juice damage the forming bile duct wall, resulting in downstream blockage and proximal cystic dilatation.
* The high incidence in specific populations and females suggests a genetic or hereditary component, though it does not strictly run in families.

### Todani Classification
The widely accepted Todani classification system categorizes these cysts into five major types based on their anatomical location and configuration.

> [!warning] Diagram Alert
> flowchart or anatomical illustration of todani classification types I to V of choledochal cysts

| Type | Frequency | Characteristics |
| :--- | :--- | :--- |
| **Type I** | 80–90% | Saccular or fusiform dilatation of the entire common hepatic duct and common bile duct. The intrahepatic ducts are normal. |
| **Type II** | Rare | Isolated protrusion or diverticulum projecting laterally from the wall of a normal-sized common bile duct. |
| **Type III** | Rare | Also known as a choledochocele. Cystic dilatation of the intraduodenal portion of the common bile duct. |
| **Type IV** | Uncommon | **Type IVA:** Multiple dilatations of both the intrahepatic biliary tree and extrahepatic biliary tree. <br> **Type IVB:** Multiple dilatations involving only the extrahepatic bile duct. |
| **Type V** | Rare | Also known as Caroli disease. Dilatation limited entirely to the intrahepatic biliary radicals. It predisposes the patient to intrahepatic stone formation, obstruction, and cholangitis. |

### Clinical Presentation
The clinical manifestations vary significantly depending on the patient's age at presentation. 

**Infants:**
* Present with overt signs of complete bile duct blockage.
* [[Jaundice]] (often takes 1-3 weeks postnatal to become evident).
* Passage of acholic stools.
* Palpable mass in the right upper abdominal quadrant, often accompanied by [[Chronic Liver Disease|hepatomegaly]]. 
* *Note: The presentation in infancy often requires workup to exclude biliary atresia.*

**Older Children:**
* Intermittent attacks of colicky [[Chronic abdominal pain|abdominal pain]].
* Intermittent bouts of biliary obstructive symptoms or [[acute pancreatitis]].

**Adults:**
* Often have vague epigastric or right upper quadrant abdominal pain. 
* Subclinical bile duct inflammation and biliary stasis may have been ongoing for years.

> **Mnemonic for Classic Presentation:**
> Remember **JAM** for the classic clinical triad of a choledochal cyst (found in only 10–20% of adult patients):
> * **J**aundice
> * **A**bdominal mass (palpable in right upper quadrant)
> * **M**ighty Pain (Abdominal pain)

### Complications
If left untreated, long-standing biliary obstruction and recurrent cholangitis can lead to severe, life-threatening complications:
1. **Malignancy:** The most worrisome complication is [[cholangiocarcinoma]]. The incidence of cancer in a choledochal cyst is 20 times greater than in the general population, with a reported rate of 10-30%. By age 50, up to 50% of patients may develop cancer in an unexcised cyst.
2. [[Cholelithiasis]] (gallstones).
3. Severe pancreatitis.
4. Hepatic abscesses.
5. Cirrhosis and [[portal hypertension]].

### Investigations and Diagnosis
* **Blood Tests:** Non-specific, but an increase in serum [[bilirubin]] indicates biliary obstruction. In severe cases, blood clotting may be decreased. Amylase and lipase levels elevate if pancreatitis is present. 
* **[[Ultrasonography]] (USG):** The initial screening study of choice. Highly sensitive and specific; involves no radiation and detects cyst walls, intrahepatic biliary dilatation, choledocholithiasis, and associated anomalies. 
* **[[Computed Tomographyscan|Computed tomography]] (CT):** Demonstrates a dilated cystic mass with water-like attenuation, clearly separated from the gallbladder. Cyst walls may appear thickened if there are recurrent episodes of cholangitis.
* **Magnetic resonance cholangiopancreatography (MRCP):** Produces a strong signal on T2-weighted images. Highly effective for defining the precise anatomy, assessing the presence of a common channel, and preoperative planning without radiation.
* **Hepatobiliary scintigraphy (HIDA scan):** Useful for assessing neonatal jaundice and confirming biliary flow or large cysts compressing the gallbladder.
* **Operative cholangiogram:** Direct contrast injection during surgery to confirm precise preoperative findings.

### Treatment and Management
The definitive treatment for choledochal cysts is complete surgical correction. The surgical approach is strictly dictated by the Todani type:

* **Type I:** Complete excision of the cyst with construction of a Roux-en-Y biliary-enteric anastomosis to safely restore biliary continuity and prevent reflux.
* **Type II:** Complete excision of the lateral diverticulum from the common bile duct, occasionally utilizing a T-tube.
* **Type III (Choledochocele):** Lesions ≤3 cm can be managed endoscopically via sphincterotomy. Lesions >3 cm (often associated with duodenal obstruction) require surgical excision.
* **Type IV:** Complete excision of the dilatated extrahepatic duct combined with a Roux-en-Y biliary-enteric anastomosis. Interventional radiological techniques or limited hepatic resection may be needed for severe intrahepatic ductal strictures or abscesses.
* **Type V (Caroli disease):** If localized to a single hepatic lobe (usually the left), a hepatic lobectomy is performed. If the patient has diffuse bilobar disease complicated by biliary cirrhosis, portal hypertension, or liver failure, they become candidates for liver transplantation.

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
