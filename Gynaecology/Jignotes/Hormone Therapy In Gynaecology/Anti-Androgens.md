---
status: pending
tags: []
subject: Gynaecology
topic: Hormone Therapy In Gynaecology
up: 122
---


# Anti-Androgens in Gynecology

Anti-androgens are a class of drugs that prevent the biological effects of [[androgens]] on responsive tissues. They are primarily used in gynecology for the treatment of dermatological manifestations of hyperandrogenism, such as [[hirsutism]], acne, and [[Alopecia Areata|alopecia]].

### Mechanism of Action
These drugs interfere with androgen activity through three main pathways:
1.  **Inhibiting androgen production** (ovarian or adrenal).
2.  **Inhibiting 5α-reductase activity** (preventing conversion of [[testosterone]] to the more potent [[dihydrotestosterone]]).
3.  **Blocking androgen receptors** at the target tissue level.

> [!warning] Diagram Alert
> Flowchart showing the mechanism of action of anti-androgens. 1. Hypothalamus/Pituitary axis suppression. 2. Inhibition of steroidogenesis in ovary/adrenal gland. 3. Inhibition of 5-alpha reductase enzyme. 4. Competitive blocking of androgen receptor in the hair follicle.

---

### Classification and Specific Agents

#### 1. Receptor Antagonists (Blockers)

**A. Spironolactone**
*   **Class:** Aldosterone antagonist (diuretic) with anti-androgenic properties.
*   **Mechanism:**
    *   Competes with dihydrotestosterone (DHT) for androgen receptors.
    *   Inhibits ovarian and adrenal androgen synthesis.
    *   Inhibits 5α-reductase activity.
*   **Dosage:** 50–200 mg daily.
*   **Side Effects:**
    *   **Menstrual irregularity** (metrorrhagia) is common (due to weak progestational activity).
    *   [[Hyperkalemia]] (potassium retention).
    *   Polyuria, hypotension, nausea, fatigue.
*   **Notes:** Often combined with [[oral contraceptives]] (OCPs) to regulate cycles and improve efficacy.

**B. Cyproterone Acetate (CPA)**
*   **Class:** Potent synthetic progestin with anti-androgenic activity.
*   **Mechanism:**
    *   Competes with DHT for androgen receptors.
    *   Suppresses gonadotropin secretion (antigonadotropic), thereby lowering testosterone levels.
    *   Inhibits 5α-reductase.
*   **Administration:** Often administered as part of a combined oral contraceptive (e.g., 2 mg CPA + 35 µg ethinyl estradiol).
*   **Side Effects:** Hepatotoxicity, fatigue, weight gain, decreased libido, depression.

**C. Flutamide**
*   **Class:** Non-steroidal anti-androgen.
*   **Mechanism:** Pure androgen receptor blocker; inhibits uptake and nuclear binding of androgens.
*   **Dosage:** 250–500 mg daily.
*   **Side Effects:**
    *   **Hepatotoxicity** (Fatal liver complications have been reported; requires monitoring of liver enzymes).
    *   Dry skin.
*   **Note:** Because it does not suppress ovulation, effective [[Human Immunodeficiency Virus#Contraception|contraception]] is mandatory to prevent feminization of a male fetus.

#### 2. 5α-Reductase Inhibitors

**A. [[5-Alpha Reductase Inhibitors|Finasteride]]**
*   **Mechanism:** Inhibits type 2 5α-reductase, preventing the conversion of testosterone to dihydrotestosterone (DHT).
*   **Dosage:** 5 mg daily.
*   **Efficacy:** Less effective than spironolactone or flutamide for hirsutism but has fewer side effects.
*   **Side Effects:** Minimal; may cause teratogenicity in male fetuses.

#### 3. Enzyme/Synthesis Inhibitors

**A. [[Ketoconazole]]**
*   **Class:** Antifungal (imidazole derivative).
*   **Mechanism:** Inhibits cytochrome P450 enzymes essential for steroid biosynthesis in the adrenal and ovary.
*   **Side Effects:** Hepatotoxicity, alopecia, nausea.
*   **Note:** Rarely used as first-line due to toxicity.

**B. Eflornithine**
*   **Formulation:** Topical cream.
*   **Mechanism:** Inhibits ornithine decarboxylase, an enzyme necessary for cell division and hair growth.
*   **Indication:** Facial hirsutism (does not treat the underlying hormonal cause, only slows hair growth).

---

### Comparison of Common Anti-Androgens

| Drug | Primary Mechanism | Key Side Effect | Notes |
| :--- | :--- | :--- | :--- |
| **Spironolactone** | Receptor Blockade + 5α-reductase inhibition | Hyperkalemia, Menstrual irregularites | Most commonly used in the US. |
| **Cyproterone Acetate** | Receptor Blockade + Antigonadotropic | Hepatotoxicity | Often combined with Ethinyl Estradiol. |
| **Finasteride** | 5α-reductase inhibition | Teratogenicity | Blocks conversion of T to DHT. |
| **Flutamide** | Pure Receptor Blockade | **Severe Liver Toxicity** | Requires liver function monitoring. |
| **Ketoconazole** | Steroid Synthesis Inhibition | Liver toxicity | Rarely used first-line. |

---

### Clinical Management Principles

1.  **Combination Therapy:**
    *   Anti-androgens are frequently prescribed *with* **Oral Contraceptive Pills (OCPs)**.
    *   **Reason:** OCPs suppress ovarian androgen production and increase Sex Hormone Binding Globulin (SHBG), lowering free testosterone. The anti-androgen blocks the action of the remaining androgen.
    *   **Safety:** Since anti-androgens can cause **feminization of a male fetus** (teratogenicity), reliable contraception (provided by the OCP) is mandatory during treatment.

2.  **Duration of Treatment:**
    *   Hair growth is slow (hair cycle is approx. 6 months).
    *   Patients must be counseled that clinical improvement in hirsutism may take **6 to 12 months** to become apparent.

3.  **Specific Contraindication:**
    *   **[[Danazol]]**: Although used in endometriosis, it has androgenic properties and should **NOT** be used to treat hirsutism as it can cause/worsen virilization.

---

### Mnemonic
To remember the drugs causing/treating Hirsutism:

**"S-C-F-F"** (Safe Clear Face Forever - Drugs treating hirsutism)
*   **S**pironolactone
*   **C**yproterone acetate
*   **F**lutamide
*   **F**inasteride

**"D-P-P"** (Don't Prescribe these - Drugs causing hirsutism)
*   **D**anazol
*   **P**henytoin
*   **P**rogestins (some androgenic types like Levonorgestrel)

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
