---
status: pending
tags: []
subject: Gynaecology
topic: Contraception
up: 168
---

# InjectableImplantable Contraceptives

### Injectable Contraceptives

Injectable contraceptives are hormonal preparations administered intramuscularly (IM) or subcutaneously (SC) to prevent pregnancy. They are highly effective, reversible, and do not require daily compliance.

#### 1. Progestin-Only Injectables
These contain no estrogen and are suitable for women who cannot tolerate estrogen or are breastfeeding.

**A. Depot Medroxyprogesterone Acetate (DMPA)**
*   **Trade Name:** Depo-Provera.
*   **Composition:** Aqueous suspension of microcrystalline medroxyprogesterone acetate.
*   **Dose and Route:**
    *   **IM:** 150 mg deep intramuscularly (gluteal or deltoid).
    *   **SC:** 104 mg subcutaneously (anterior thigh or abdomen).
*   **Schedule:** Every 3 months (12-13 weeks).
*   **Mechanism of Action (MOA):**
    1.  **Inhibition of Ovulation:** Suppresses the [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]] from the pituitary (primary mechanism).
    2.  **Cervical Mucus:** Thickens mucus, making it impermeable to sperm.
    3.  **Endometrium:** Causes endometrial atrophy (thinning), preventing implantation.
*   **Return to Fertility:** Delayed. It takes a median of 10 months from the last injection for ovulation to resume.
*   **Specific Advantages:**
    *   Reduces the risk of [[endometrial cancer]] (protective effect).
    *   Reduces sickle cell crises (stabilizes RBC membrane).
    *   Raises seizure threshold (beneficial in [[epilepsy]]).
    *   Treats [[endometriosis]] and pain associated with it.
*   **Specific Side Effects:**
    *   **Bone Mineral Density (Bone mineral density):** Reversible reduction in BMD with long-term use. FDA boxed warning advises limiting use to 2 years unless other methods are inadequate.
    *   **Weight Gain:** Average gain of ~5.1 kg over 3 years.

**B. Norethisterone Enanthate (NET-EN)**
*   **Dose and Route:** 200 mg deep IM.
*   **Schedule:** Every 2 months (8 weeks).
*   **Side Effects:** Similar to DMPA (irregular bleeding), but shorter duration of action allows faster return to fertility.

#### 2. Combined Injectable Contraceptives (CICs)
These contain both estrogen and progestin, offering better cycle control than progestin-only methods.

*   **Preparations:**
    *   **Cyclofem / Cycloprovera:** 25 mg DMPA + 5 mg Estradiol Cypionate.
    *   **Mesigyna:** 50 mg NET-EN + 5 mg Estradiol Valerate.
*   **Schedule:** Monthly administration.
*   **Advantage:** More regular bleeding patterns compared to DMPA/NET-EN.

---

### Implantable Contraceptives (Subdermal Implants)

These are Long-Acting Reversible Contraceptives (LARC) placed subdermally, usually in the upper arm. They release a steady low dose of progestin.

#### 1. Etonogestrel Implants (Single Rod)
*   **Types:**
    *   **Implanon:** Single rod containing 68 mg of etonogestrel (3-keto-desogestrel).
    *   **Nexplanon:** Newer version; radiopaque (detectable by X-ray) and has a preloaded applicator to prevent deep insertion.
*   **Duration:** 3 years.
*   **MOA:** primarily inhibition of [[ovulation]]; also thickens cervical mucus.
*   **Insertion Site:** Subdermally on the inner aspect of the non-dominant upper arm, 8-10 cm proximal to the medial humeral condyle.
*   **Pearl Index:** 0.38 (Highly effective, comparable to sterilization).

> [!warning] Diagram Alert
> Illustration of Implanon/Nexplanon insertion technique showing the needle angle and subdermal placement in the inner upper arm

#### 2. Levonorgestrel Implants (Multi-Rod)
*   **Types:**
    *   **Norplant:** 6 capsules (Obsolete/removed from market).
    *   **Jadelle (Norplant II):** 2 rods, each containing 75 mg levonorgestrel.
    *   **Sino-implant:** 2 rods, containing 75 mg levonorgestrel each.
*   **Duration:**
    *   Jadelle: 5 years.
    *   Sino-implant: 4 years.
*   **MOA:** Primarily thickens cervical mucus; ovulation inhibition occurs in ~50% of cycles.

---

### Side Effects and Complications (Injectables & Implants)

| System | Effect | Description |
| :--- | :--- | :--- |
| **Menstrual** | **Irregular Bleeding** | Most common cause for discontinuation. Includes spotting, prolonged bleeding, or [[amenorrhea]]. |
| **Metabolic** | **Weight Gain** | More pronounced with DMPA; minimal with implants. |
| **Skeletal** | **Bone Density Loss** | Specific to DMPA (reversible upon discontinuation). |
| **Dermatologic** | **Acne** | May occur with implants due to progestogenic activity. |
| **Local** | **Insertion Site** | Bruising, infection, or migration (rare) for implants. |

**Mnemonic for DMPA Side Effects: "The 3 Bs"**
*   **B**lood (Irregular bleeding)
*   **B**ones (Decreased density)
*   **B**ulk (Weight gain)

---

### Contraindications (WHO Medical Eligibility Criteria)

**Absolute Contraindications (Category 4):**
*   Current [[breast cancer]].
*   Current pregnancy.
*   Unexplained vaginal bleeding (before evaluation).

**Relative Contraindications (Category 3 - Risks > Benefits):**
*   Severe cirrhosis or active liver tumors (benign or malignant).
*   History of breast cancer (disease-free for >5 years).
*   **For DMPA specifically:** Multiple risk factors for [[Cardiovascular Diseases|cardiovascular disease]] (e.g., older age, smoking, diabetes, hypertension) due to theoretical hypoestrogenic effects on lipids.

---

### Advantages vs. Disadvantages

| Feature | Injectables (DMPA) | Implants (Implanon/Jadelle) |
| :--- | :--- | :--- |
| **Compliance** | Requires visit every 3 months | "Fit and forget" for 3-5 years. |
| **Efficacy** | Failure rate ~0.3% (typical use 3%) | Extremely high (Pearl Index ~0.05%). |
| **Reversibility** | **Delayed** return to fertility (~10 months) | **Rapid** return to fertility after removal. |
| **Privacy** | High (no visible device) | Palpable rod in arm. |
| **Lactation** | Safe (does not affect milk quantity/quality) | Safe. |
| **Non-contraceptive Benefits** | Reduces endometrial cancer risk, sickle cell crises, seizures | Reduces dysmenorrhea. |

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
