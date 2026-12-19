---
status: pending
tags: []
subject: Biochemistry
topic: Minerals
up: 683
---

# Selenium

### Selenium (Se)

Selenium is an essential trace element (micromineral) that plays a critical role in cellular antioxidant defense, thyroid hormone metabolism, and reproductive health. It is fundamentally integrated into human biochemistry via selenoproteins.

#### Basic Profile and Requirements
*   **Total Body Content:** Varies based on environmental soil concentrations.
*   **Recommended Dietary Allowance (RDA):** 50–200 µg/day.
*   **Normal Serum Level:** 50–100 µg/dL.
*   **Dietary Sources:** Cereals, meat, fish, and nuts. The concentration heavily depends on the selenium content of the soil in which the food crops are grown.

#### Biochemical Functions
**1. Component of [[Selenocysteine]] (The 21st Amino Acid)**
*   Unlike other minerals that act as simple cofactors, selenium is incorporated directly into the polypeptide chain during protein biosynthesis as selenocysteine.
*   The **UGA codon** (typically a stop codon) acts as the specific codon for the direct insertion of selenocysteine into developing selenoproteins.

**2. Antioxidant Defense (Synergism with [[Vitamin E]])**
*   Selenium acts as a powerful non-specific intracellular antioxidant.
*   It operates synergistically with Vitamin E to protect cell membranes from [[lipid peroxidation]].
*   **Sparing Action:** Adequate selenium availability reduces the requirement for Vitamin E, and vice versa. In selenium deficiency, tissue Vitamin E stores are rapidly depleted.

**3. Reproductive Health**
*   Selenium is highly concentrated in the testes, specifically in the mid-piece of spermatozoa within the [[mitochondria]].
*   It is strictly required for the normal development, motility, and structural integrity of spermatozoa.

#### Major Selenoproteins (Selenium-Dependent Enzymes)

| Enzyme | Biochemical Role | Clinical Significance |
| :--- | :--- | :--- |
| **Glutathione peroxidase** | Acts as a free radical scavenger; detoxifies [[Hydrogen Peroxide as Disinfectant\|hydrogen peroxide]] (H2O2) and lipid peroxides into water and harmless alcohols. | Protects [[Red Cells\|erythrocytes]] and cell membranes from oxidative damage and hemolysis. |
| **5'-deiodinase** (Type 1 Deiodinase) | Catalyzes the conversion of inactive [[Thyroxine]] (T4) to the active [[Triiodothyronine]] (T3). | Deficiency leads to impaired thyroid function and symptoms of [[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]. |
| **Thioredoxin reductase** | Participates in the regeneration of reduced thioredoxin, facilitating nucleotide metabolism and reducing oxidative stress. | Crucial for DNA synthesis and cellular redox homeostasis. |

> **Mnemonic for Selenium-dependent enzymes:** **"G-T-T"**
> **G**lutathione peroxidase
> **T**hioredoxin reductase
> **T**hyroid hormone deiodinase (5'-deiodinase)

> [!warning] Diagram Alert
> Flowchart illustrating the synergistic antioxidant mechanism of Selenium (via Glutathione Peroxidase in the cytosol/aqueous phase) and Vitamin E (in the lipid membrane phase) clearing reactive oxygen species

#### Selenium Deficiency
Deficiency states are often geographically linked to regions with selenium-poor soil (e.g., parts of China and Russia) or occur in patients on long-term total parenteral nutrition (TPN) without trace mineral supplementation. 

**1. Keshan Disease**
*   An endemic cardiomyopathy primarily affecting children and young women in the Keshan province of China.
*   **Clinical Features:** Multifocal myocardial necrosis, cardiac enlargement (cardiomegaly), [[Heart failure|congestive heart failure]], and severe [[cardiac arrhythmias]].
*   **Prevention:** Highly responsive to prophylactic supplementation with sodium selenite.

**2. Kashin-Beck Disease**
*   An endemic, chronic osteoarthropathy (degenerative joint disease) affecting cartilage.
*   **Clinical Features:** Degeneration of articular cartilage, shortening of fingers and long bones, severe joint enlargement, and growth retardation.

**3. Other Deficiency Manifestations**
*   [[Muscular dystrophy]] and striated muscle degeneration.
*   Impaired [[spermatogenesis]] and male infertility.
*   Liver necrosis and cirrhosis.
*   Increased susceptibility to hypothyroidism (due to decreased 5'-deiodinase activity).

#### Selenium Toxicity (Selenosis)
Toxic accumulation occurs due to occupational exposure (e.g., metal polishes, anti-rust compounds) or over-supplementation.

*   **Garlicky Breath Odor:** The most characteristic hallmark of selenosis, caused by the exhalation of volatile dimethyl selenide.
*   **Dermatological/Appendage signs:** Diffuse hair loss ([[Alopecia Areata|alopecia]]), brittleness, and falling out of nails.
*   **Gastrointestinal signs:** Nausea, vomiting, severe [[Epidemiology & control of acute diarrheal disease|diarrhea]], and weight loss.
*   **Neuromuscular signs:** Skeletal muscle degeneration and neurological disturbances.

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
