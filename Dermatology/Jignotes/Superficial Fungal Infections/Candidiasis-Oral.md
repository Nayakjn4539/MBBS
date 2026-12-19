---
status: pending
tags: []
subject: Dermatology
topic: Superficial Fungal Infections
up: 126
---

# Candidiasis-Oral

### Oral Candidiasis (Oral Thrush)

**[[Candidiasis-Oral|Oral candidiasis]]**, commonly known as thrush, is a superficial fungal infection of the oral mucous membranes. It is primarily caused by the opportunistic fungal pathogen **[[Candida albicans]]**. 

#### Etiology and Pathogenesis
*   **Causative Organism:** Candida albicans is a dimorphous fungus (existing in both yeast and filamentous forms) that acts as a normal commensal in the oral mucosa of up to 50% of healthy individuals.
*   **Pathogenesis:** The commensal yeast becomes pathogenic only when the host's local or systemic defenses are altered, leading to unchecked proliferation. Tissue invasion by Candida is characterized by vertical orientation of pseudohyphae into the stratum corneum or superficial mucosa. 

*Mnemonic for Predisposing Factors of Candidiasis: **CANDIDA***
*   **C** - **Corticosteroids** (systemic or inhaled)
*   **A** - **Antibiotics** (especially prolonged use of broad-spectrum antibiotics)
*   **N** - **Neonates** (immature immune system, infection acquired from maternal vaginal tract) / **Nutritional deficiency**
*   **D** - **[[Diabetes mellitus]]** and other endocrinopathies
*   **I** - **[[Immunosuppression]]** (e.g., [[acquired immunodeficiency syndrome]] / [[human immunodeficiency virus]], malignancies, chemotherapy)
*   **D** - **Dentures** (poorly fitting) and other local anatomic factors
*   **A** - **Altered moisture** (excessive salivation, lip licking)

---

#### Clinical Variants of Oral Candidiasis

> [!warning] Diagram Alert
> Illustration showing the different clinical presentations of oral candidiasis on the tongue, buccal mucosa, and angles of the mouth

| Clinical Variant | Morphology and Characteristics |
| :--- | :--- |
| **Pseudomembranous candidiasis (Oral Thrush)** | Characterized by grayish-white, curd-like membranous plaques ("pseudomembrane") on the buccal mucosa, [[tongue]], gums, and palate. The plaques *can be rubbed off* with a spatula, revealing a moist, raw, red, and occasionally bleeding base. Severe cases may extend into the pharynx and esophagus. |
| **Chronic hyperplastic candidiasis (Candidal leukoplakia)** | Presents as firm, irregular white plaques primarily on the cheeks and tongue, often surrounded by an erythematous halo. Unlike thrush, these plaques *cannot* be easily scraped or rubbed off. |
| **Acute atrophic candidiasis** | Commonly known as "antibiotic sore tongue." Characterized by painful, red plaques with mucosal thinning, frequently following broad-spectrum antibiotic therapy. |
| **Chronic atrophic candidiasis** | Also known as "denture mouth" or "denture stomatitis." Presents as distinct red plaques localized strictly under poorly fitting dentures. |
| **Median rhomboid glossitis** | A shiny, oval or diamond-shaped red elevation situated in the midline on the dorsum of the tongue, directly in front of the circumvallate papillae. It is devoid of papillae and may be surmounted by pale-yellow papules. If an identical inflamed "kissing" lesion appears on the palate directly above it, human immunodeficiency virus infection should be strongly suspected. |
| **Angular cheilitis (Perlèche)** | Presents as painful fissures, soreness, and maceration at the angles of the mouth. May extend outward into facial folds. Predisposed by poor nutrition, over-closure of the bite (e.g., missing teeth), and constant lip licking. |

---

#### Diagnosis and Investigations
The diagnosis of oral candidiasis is primarily clinical but is easily confirmed through simple bedside laboratory tests:

1. **Potassium Hydroxide (KOH) Mount:**
   *   Scrapings from the oral lesions are placed on a glass slide with 10–20% [[KOH Mount|potassium hydroxide]] to dissolve background keratin. 
   *   *Microscopic findings:* A classic "spaghetti and meatballs" appearance is generally associated with *Malassezia*, but for Candida, the KOH preparation demonstrates branching pseudohyphae and budding yeast cells (spores).
2. **Gram Stain:**
   *   Smears reveal dense, gram-positive, ovoid bodies measuring 2–5 µm in diameter. 
3. **Culture:**
   *   Culturing on **Sabouraud glucose agar** (or Sabouraud dextrose agar) yields creamy, grayish, moist colonies within about 4 days.
   *   Culturing on **cornmeal agar** specifically stimulates the production of characteristic thick-walled, round **chlamydospores**. 
   *   **CHROMagar** can be used to differentiate various *Candida* species based on colony color.
4. **Reynold-Braude Phenomenon:** 
   *   A rapid identification method where *Candida albicans* forms **germ tubes** within two hours when incubated in human serum at 37°C.
5. **Histopathology (Special Stains):**
   *   Biopsies stained with **Periodic acid-Schiff (PAS)** easily detect the budding yeast and vertically oriented pseudohyphae. 
   *   **Gomori methenamine silver (GMS)** staining is also strongly positive. 

---

#### Treatment and Management

**1. General & Supportive Measures:**
*   Identify and correct underlying predisposing factors: optimize glycemic control in patients with diabetes mellitus, cease unnecessary broad-spectrum antibiotics, and evaluate for immunodeficiency in recurrent or severe cases.
*   Improve dental hygiene and correct poorly fitting dentures. 

**2. Topical Antifungal Therapy:**
*   Often sufficient for benign, uncomplicated disease.
*   **[[Nystatin]]** oral suspension (100,000 to 500,000 IU) used as a "swish and swallow" rinse 4 times daily.
*   **[[Clotrimazole]]** troches or lozenges dissolved slowly in the mouth. 

**3. Systemic Antifungal Therapy:**
*   Reserved for extensive, recurrent infections, chronic mucocutaneous candidiasis, or infections in immunocompromised individuals (e.g., [[AIDS]] patients).
*   **[[Fluconazole]]:** 100 mg orally once daily for 7 to 14 days. For recurrent oral candidiasis in immunocompromised states, it may be given as a 150 mg weekly suppressive dose. 
*   **[[Itraconazole]]** (200 mg daily) or **[[Ketoconazole]]** are effective alternatives for resistant cases.

**4. Specific Management of Angular Cheilitis:**
*   Correct anatomical defects (e.g., replace lost teeth or increase denture height to "open the bite").
*   Topical application of nystatin combined with [[hydrocortisone]] ointment. 
*   If secondary bacterial infection with **[[Staphylococcus aureus]]** is suspected, combination therapy with **[[mupirocin]]** ointment is recommended.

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
