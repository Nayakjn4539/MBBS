---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Spleen
up: 327
---

### Congenital Abnormalities of the Spleen

The [[spleen]] develops from condensations of mesoderm in the dorsal mesogastrium during the sixth week of embryonic development. Deviations during this process result in various congenital anomalies.

> [!warning] Diagram Alert
> Embryology of the spleen developing in the dorsal mesogastrium showing the gastrosplenic and lienorenal ligaments

#### 1. Splenunculi (Accessory Spleens)
This is the most common congenital anomaly of the spleen, occurring in approximately 10–30% of individuals.

*   **Pathophysiology:** These are nodules of normal splenic tissue that fail to fuse with the main body of the spleen during development.
*   **Location:**
    *   **Most Common:** Near the splenic hilum.
    *   **Other Sites:**
        *   Tail of the [[pancreas]].
        *   Gastrosplenic ligament.
        *   Lienorenal ligament.
        *   Greater omentum.
        *   [[Mesentery]].
        *   Along the gonadal vessels or in the gonads (due to the close proximity of the developing genital ridge).
*   **Clinical Significance:**
    *   Usually asymptomatic and found incidentally.
    *   **Recurrence of Disease:** In hematological conditions like Idiopathic Thrombocytopenic Purpura (ITP) or [[hereditary spherocytosis]], if splenunculi are missed during [[splenectomy]], they will undergo hypertrophy (compensatory enlargement). This leads to the recurrence of the disease and treatment failure.
*   **Investigation:** Radioisotope scanning (using heat-damaged erythrocytes) can identify functioning accessory tissue.

**Mnemonic for Splenunculi Locations: "Hi P L O G"**
*   **Hi**lum
*   **P**ancreas (tail)
*   **L**igaments (Gastrosplenic/Lienorenal)
*   **O**mentum
*   **G**onads

---

#### 2. Wandering Spleen (Splenoptosis)
A rare condition where the spleen is unduly mobile and not fixed in its normal anatomical position in the left hypochondrium.

*   **Etiology:** Caused by the failure of the dorsal mesogastrium to fuse with the posterior abdominal wall. This results in a long splenic pedicle and lax supporting ligaments.
*   **Demographics:** More common in females.
*   **Clinical Features:**
    *   May present as a movable abdominal mass.
    *   Often found in the umbilical region or pelvis.
    *   Can mimic other abdominal masses.
*   **Complications:**
    *   **Torsion:** The long pedicle makes the spleen prone to torsion, leading to acute ischemia and splenic infarction. This presents as an acute abdomen.
*   **Diagnosis:**
    *   **[[Computed Tomographyscan|CT scan]]:** Is diagnostic. It shows the absence of the spleen in its normal left subphrenic position and perfusion defects if torsion has occurred.
*   **Treatment:**
    *   **No Ischemia:** Splenopexy (surgical fixation of the spleen).
    *   **Ischemia/Infarction:** Splenectomy.

---

#### 3. Splenic Agenesis (Asplenia)
*   **Definition:** Complete absence of the spleen.
*   **Incidence:** Very rare.
*   **Associations:** Usually associated with severe congenital heart defects and situs inversus.

---

#### 4. Polysplenia
*   **Definition:** Presence of multiple small spleens rather than a single organ.
*   **Associations:** Often associated with situs ambiguus (bilateral left-sidedness) and cardiac anomalies.

---

#### 5. Congenital Splenic Cysts
*   **Epidermoid Cysts:** These are true cysts lined by squamous epithelium.
*   **Incidence:** Constitute about 10% of non-parasitic cysts.
*   **Characteristics:**
    *   Usually asymptomatic.
    *   Often present in the 3rd decade of life.
    *   May present with a splenic mass, chest pain, or left shoulder pain if size exceeds 8 cm.
    *   **Markers:** May show positivity for CA 19-9 and Carcinoembryonic antigen (CEA).
*   **Management:** Splenectomy or partial splenectomy if symptomatic or very large (>5 cm) to prevent rupture.

---

### Summary Table: Congenital Spleen Anomalies

| Anomaly | Key Feature | Clinical Importance | Management |
| :--- | :--- | :--- | :--- |
| **Splenunculi** | Accessory splenic tissue | Causes recurrence of ITP/hemolytic anemia if missed | Remove during therapeutic splenectomy |
| **Wandering Spleen** | Long pedicle, mobile | Prone to torsion and ischemia | Splenopexy or Splenectomy |
| **Asplenia** | Absent spleen | Assoc. with severe cardiac defects | Prophylactic vaccination/antibiotics |
| **Polysplenia** | Multiple small spleens | Assoc. with situs ambiguus | Treat associated anomalies |
| **Congenital Cysts** | Epithelial lining | Risk of rupture if large | Excision if >5 cm |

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
