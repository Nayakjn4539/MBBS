---
status: pending
tags: []
subject: Obstetrics
topic: Abnormalities Of The Puerperium
up: 213
---

# Breast Complications in Puerperium

#### 1. [[Breast feeding problems#Breast Engorgement|Breast Engorgement]]
*   **Pathophysiology:** Occurs due to an exaggerated physiologic response to milk production and the accompanying venous congestion or lymphatic congestion in the breast tissue. 
*   **Clinical Features:**
    *   Breasts become abnormally full, heavy, hard, and tender.
    *   May be accompanied by a transient rise in maternal body temperature.
*   **Management:**
    *   Encourage frequent and exclusive breastfeeding to ensure adequate emptying of the breast.
    *   Use of warm compresses before feeding to stimulate let-down, and cold compresses after feeding to reduce edema.
    *   Mild [[Teratology and prescribing in pregnancy#Analgesics|analgesics]] for pain relief.
    *   If suppression of lactation is medically indicated (e.g., in cases of [[intrauterine fetal death]] or maternal choice), [[prolactin inhibitors]] such as [[Bromocriptine]] or Cabergoline can be prescribed.

#### 2. Cracked Nipples and Retracted Nipples
*   **Etiology:** Primarily results from poor attachment or improper latching of the infant's mouth during breastfeeding.
*   **Clinical Significance:** They are extremely painful and serve as an entry point for bacteria, acting as the major predisposing factor for puerperal mastitis.
*   **Management:**
    *   **Prevention:** Prenatal preparation is key. Abnormalities like a cracked nipple or depressed nipple should be adequately evaluated and treated prenatally, alongside maintaining good breast hygiene.
    *   Correcting the baby's feeding position and latch technique.
    *   Applying expressed hindmilk to the nipple after feeds and letting it air dry.

#### 3. Puerperal Mastitis
*   **Definition:** A parenchymatous infection of the mammary gland.
*   **Onset:** Typically manifests in the 3rd or 4th week of the puerperium.
*   **Etiology:**
    *   **Most Common Organism:** *[[Staphylococcus aureus]]*.
    *   **Other Organisms:** Coagulase-negative Staphylococci, *[[Alpha-hemolytic Streptococci#Viridans Streptococci|Viridans Streptococci]]*.
    *   **Source of Infection:** The immediate source of the organism is almost always the infant’s nose and throat.
*   **Predisposing Factors:** Fissures, abrasions, or cracked nipples.
*   **Clinical Features:**
    *   Almost always a unilateral presentation.
    *   Patient presents with mastalgia (severe breast pain), high fever, and chills.
    *   On physical examination: The affected breast tissue is warm, red, swollen, and erythematous.
    *   *Note:* No induration, fluctuance, or pus extrusion is seen at this uncomplicated stage.
*   **Management:**
    *   **Breastfeeding:** Mastitis is *not* a contraindication for breastfeeding. The mother should strongly be encouraged to continue breastfeeding from *both* breasts to prevent milk stasis and ductal engorgement.
    *   **Medical Therapy:**
        *   **Drug of Choice (DOC):** [[Dicloxacillin]] is used for empirical therapy.
        *   **Alternative:** [[Erythromycin]] (indicated for patients who are allergic to penicillin).
        *   **Duration:** Antibiotics must be administered for a full course of 10–14 days.

*Mnemonic for Mastitis Management: **"The 3 M's"** = **M**ilk emptying (continue feeding) + **M**edications (Dicloxacillin/Erythromycin) + **M**onitor for abscess.*

#### 4. Breast Abscess
*   **Definition:** A localized collection of pus within the breast tissue. It occurs as a severe complication in approximately 10% of women suffering from puerperal mastitis.
*   **Clinical Suspicion:**
    *   Should be highly suspected when defervescence (resolution of fever) does not follow within 48 to 72 hours of appropriate mastitis antibiotic therapy.
    *   Presence of a palpable mass, induration, or fluctuance upon palpation.
*   **Diagnosis:** Sonographic imaging is highly valuable and recommended to confirm the fluid collection and rule out simple mastitis.
*   **Management:**
    *   **Surgical Drainage:** Traditional and definitive therapy is incision and drainage (I&D), which usually requires general anesthesia.
    *   **Surgical Technique:** The incision should be carefully placed corresponding to Langer skin lines to ensure an optimal cosmetic result. 
    *   **Wound Care:** The resulting cavity is loosely packed with gauze, which is then replaced at the end of 24 hours with a smaller pack to allow healing from the inside out.
    *   **Special Circumstance (HIV):** In resource-poor settings where HIV-positive mothers continue to breastfeed, if a breast abscess or mastitis occurs, it is recommended to *stop* feeding from the infected breast. This is because HIV RNA levels significantly increase in the affected breast milk. These levels will only return to baseline after the inflammatory symptoms completely resolve.

> [!warning] Diagram Alert
> flowchart showing the clinical progression from a cracked nipple to puerperal mastitis and eventually to a breast abscess, outlining the key clinical signs, imaging steps, and treatment shifts at each stage

### Summary Comparison Table

| Feature | Puerperal Mastitis | Breast Abscess |
| :--- | :--- | :--- |
| **Pathology** | Diffuse parenchymatous infection | Localized encapsulated collection of pus |
| **Onset/Timing** | 3rd to 4th week postpartum | Delayed, often following unresolved mastitis (48-72h post-antibiotics) |
| **Key Signs** | Warm, red, swollen, tender, fever | Palpable mass, fluctuance, persistent fever despite antibiotics |
| **Primary Imaging** | Usually a clinical diagnosis | Sonographic imaging |
| **Treatment** | Dicloxacillin or Erythromycin (10-14 days) | Surgical incision and drainage under general anesthesia |
| **Breastfeeding** | Continue feeding from both breasts | May require temporary cessation on the affected side (Strictly contraindicated on the affected side in HIV+ mothers) |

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
