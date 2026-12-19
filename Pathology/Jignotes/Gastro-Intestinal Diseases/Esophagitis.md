---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 569
---

# Esophagitis

Esophagitis refers to the inflammation of the esophageal mucosa. It is a common manifestation of various gastrointestinal and systemic conditions, characterized by mucosal injury, cellular infiltration, and subsequent tissue remodeling. 

### Classification and Etiology

The major types of esophagitis include:
1.  **[[Gastro-oesophageal reflux Disease|Gastroesophageal Reflux Disease]] (GERD) / [[Reflux Esophagitis]]**
2.  **Eosinophilic Esophagitis**
3.  **Infectious Esophagitis**
4.  **Secondary Esophagitis** (e.g., due to [[Achalasia Cardia|achalasia]])

*Mnemonic to remember the common causes of Esophagitis:*
**CHEER** up the Esophagus!
*   **C**andida (Infectious)
*   **H**erpes (Infectious)
*   **E**osinophilic (Allergic/Atopic)
*   **E**rosive Reflux (GERD)
*   **R**etention of food (Secondary to Achalasia)

---

### 1. Gastroesophageal Reflux Disease (GERD)

Gastroesophageal reflux disease is a chronic, diffuse erosive or ulcerative esophagitis.

**Pathogenesis**
*   Normally, the esophageal lining is well-protected from gastric acids by abundant submucosal glands (located in the proximal and distal esophagus) that secrete mucin and bicarbonate.
*   The tone of the [[lower esophageal sphincter]] (LES) acts as a physical barrier to prevent the reflux of acidic gastric contents.
*   When these protective mechanisms fail or are overwhelmed, prolonged exposure to gastric acid results in mucosal injury and chronic inflammation.

**Gross and Endoscopic Features**
*   The normal sharp demarcation between the pale squamous epithelium and the pink columnar epithelium at the gastroesophageal junction is lost.
*   The affected distal esophageal mucosa appears red, erythematous, and friable, often bleeding upon endoscopic contact.
*   Dilated mucosal blood vessels and inflammatory cells are grossly evident.
*   Advanced and chronic cases exhibit nodularity, stricture formation, mucosal ulcerations, and erosions.

**Microscopic Features**
*   **Early Stage:** The lamina propria and epithelium show infiltration by polymorphonuclear leukocytes (neutrophils) and [[Neutrophil Structure and Function|eosinophils]].
*   **Chronic Stage:** Characterized by lymphocytic infiltration and progressive fibrosis involving all layers of the esophageal wall.
*   **Epithelial Changes:** Hallmark features include basal cell hyperplasia and deep elongation of the connective tissue papillae, which extend close to the surface epithelium.

**Complications**
*   **[[Barrett's Esophagus]]:** A severe complication of long-standing reflux where the normal distal squamous mucosa is replaced by metaplastic columnar epithelium of the intestinal type. This metaplasia provides greater resistance to acid injury but carries a significant risk of progressing to dysplasia and esophageal adenocarcinoma.

> [!warning] Diagram Alert
> Flowchart showing the pathogenesis and morphological progression of GERD evolving into Barrett's esophagus

---

### 2. Eosinophilic Esophagitis

Eosinophilic esophagitis is a distinct clinicopathological entity closely linked to allergic and immunological responses.

**Clinical Presentation**
*   Patients typically present with [[dysphagia]] and recurrent symptoms of food impaction.
*   It is strongly associated with atopy, frequently coexisting in patients with [[atopic dermatitis]], [[allergic rhinitis]], asthma, and peripheral [[Pulmonary Eosinophilia|eosinophilia]].

**Microscopic Features**
*   The definitive diagnostic feature is a marked predominance of eosinophils infiltrating the esophageal mucosa.

---

### 3. Infectious Esophagitis

Infections of the esophagus generally occur in debilitated, immunocompromised, or post-antibiotic therapy patients.

#### Candida Esophagitis
*   **Pathogenesis:** Often seen in newborns, severely debilitated individuals, patients on prolonged corticosteroid therapy, or following broad-spectrum antibiotic use that destroys competing normal bacterial flora. It is also a classic opportunistic infection in HIV-positive patients.
*   **Clinical Presentation:** Primarily presents with severe dysphagia.
*   **Gross/Endoscopic Features:** Takes the form of a superficial infection characterized by florid fungal proliferation. It creates gray-white, dirty-looking pseudomembranes (white plaques) composed of matted organisms and inflammatory debris firmly attached to the esophageal mucosa. The underlying mucosa displays intense hyperemia and inflammation.
*   **Microscopic Features:** Histological staining (such as hematoxylin and eosin) reveals a dense mat of *Candida* species, identifiable as yeast, pseudohyphae, and true hyphae invading the superficial epithelium.

#### Herpes Esophagitis
*   **Pathogenesis:** Caused by the [[Herpes simplex virus]], it often presents as a severe, necrotizing infection in immunocompromised hosts.
*   **Complications:** The viral lesions frequently undergo superinfection with bacteria or fungi, compounding the tissue destruction.

---

### 4. Secondary Esophagitis

*   **Achalasia-Associated Esophagitis:** The failure of the lower esophageal sphincter to relax leads to stasis and retention of food. This retained material causes physical and chemical irritation, leading to a secondary esophagitis that may eventually cause severe esophageal ulceration and hematemesis.

---

### Summary of Esophagitis Subtypes

| Type of Esophagitis | Key Etiology/Associations | Endoscopic/Gross Findings | Characteristic Microscopic Features |
| :--- | :--- | :--- | :--- |
| **GERD / Reflux** | Acid reflux, impaired LES | Erythema, friability, loss of squamocolumnar junction | Basal cell hyperplasia, elongated papillae, mixed inflammatory cells |
| **Eosinophilic** | Atopy (asthma, rhinitis) | Mucosal rings/furrows, strictures | Dense intraepithelial eosinophils |
| **Candida** | Immunosuppression, antibiotics | Gray-white pseudomembranes / plaques | Matted fungal pseudohyphae and yeast |
| **Secondary** | Achalasia (food stasis) | Dilated esophagus with retained food | Nonspecific inflammation, mucosal ulceration |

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
