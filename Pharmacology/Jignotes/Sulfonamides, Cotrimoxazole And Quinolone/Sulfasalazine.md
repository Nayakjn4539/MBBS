---
status: pending
tags: []
subject: Pharmacology
topic: Sulfonamides, Cotrimoxazole And Quinolone
up: 922
---

# Sulfasalazine

**Sulfasalazine** is an orally administered prodrug belonging to the sulfonamide class of antimicrobial agents. While originally developed to act as an antibiotic and anti-inflammatory, it is primarily utilized today for its potent anti-inflammatory properties in the gastrointestinal tract and joints.

#### **Chemistry and Pharmacokinetics**
*   **Structure:** It consists of **5-aminosalicylic acid** (5-ASA, also known as mesalamine) linked covalently to **sulfapyridine** via an azo bond. 
*   **Absorption:** The azo linkage in sulfasalazine is specifically designed to prevent premature absorption in the upper gastrointestinal tract.
*   **Metabolism & Activation:** Upon reaching the distal [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] (specifically the colon), resident gut microbiota possessing **bacterial azoreductases** reduce and cleave the azo bond. 
*   **Metabolites:** This cleavage releases two components:
    1.  **5-aminosalicylic acid (5-ASA):** The pharmacologically active moiety responsible for local anti-inflammatory effects in the colon. 
    2.  **Sulfapyridine:** A sulfonamide antibiotic moiety that is absorbed systemically and is primarily responsible for the majority of the drug's adverse effects.
*   **Inactivation:** The active 5-aminosalicylic acid can be subsequently inactivated by bacterial arylamine N-acetyltransferases. The activity of these inactivating enzymes can vary over a 10-fold range among individuals, leading to significant interindividual variability in drug metabolism and therapeutic efficacy.

> [!warning] Diagram Alert
> mechanism of cleavage of sulfasalazine by bacterial azoreductase in the colon into 5-aminosalicylic acid and sulfapyridine

#### **Mechanism of Action**
*   **In [[Inflammatory Bowel Disease]]:** The locally released **5-aminosalicylic acid** acts directly on the colonic mucosa. It inhibits local inflammatory pathways, including the suppression of prostaglandin and leukotriene synthesis, thereby inhibiting inflammation within the colon of patients with [[ulcerative colitis]]. 
*   **In [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]:** The exact mechanism of action in rheumatoid arthritis remains incompletely understood, but it exerts disease-modifying antirheumatic properties, potentially via modulation of inflammatory mediators and immune cell function.

#### **Clinical Uses**
Sulfasalazine is extensively used in the management of specific autoimmune and inflammatory conditions:
1.  **Inflammatory Bowel Disease (IBD):** It is a staple therapy for inducing and maintaining remission in ulcerative colitis and [[Crohn's disease]]. 
2.  **Rheumatoid Arthritis (RA):** It is used as a second-line disease-modifying antirheumatic drug (DMARD) for milder cases of RA. It may be used as monotherapy or combined with **[[methotrexate]]**. Its efficacy can also be enhanced when used in combination with **leflunomide**. 
    *   *Dose in RA:* 1 to 3 g/day administered in 2 to 3 divided doses.

#### **Adverse Effects**
The toxicity profile of sulfasalazine is largely attributed to the systemic absorption of the **sulfapyridine** metabolite. 
*   **Gastrointestinal:** Nausea, vomiting, and gastric irritation.
*   **Hypersensitivity:** Skin eruptions, fever, and severe allergic reactions such as **[[Stevens-Johnson syndrome]]** and [[toxic epidermal necrolysis]].
*   **Hepatic:** Hepatitis and severe liver damage with jaundice (requires assessment of liver function prior to therapy).
*   **Hematologic:** Bone marrow depression and cyanosis due to [[methemoglobinemia]]. It can also trigger acute hemolytic anemia in patients with **[[glucose-6-phosphate dehydrogenase deficiency]]**.
*   **Renal:** Acute [[Acute renal failure|renal failure]] secondary to [[Glomerulonephritis#Interstitial Nephritis|interstitial nephritis]] or crystalluria (precipitation of acetylated metabolites in the urine).

#### **Mnemonic for Sulfonamide / Sulfasalazine Toxicity**
> **SULFA** 
> **S**tevens-Johnson syndrome / **S**kin rashes
> **U**pset stomach (nausea, vomiting)
> **L**iver damage (hepatitis)
> **F**ever
> **A**nemia (Hemolytic in G6PD deficiency / Bone marrow depression)

#### **Summary Table: Pharmacological Profile of Sulfasalazine**

| Feature | Description |
| :--- | :--- |
| **Drug Class** | Sulfonamide derivative, Prodrug |
| **Active Moiety** | 5-aminosalicylic acid (5-ASA) |
| **Toxic Moiety** | Sulfapyridine |
| **Site of Activation** | Colon (via bacterial azoreductases) |
| **Primary Indications** | Ulcerative colitis, Rheumatoid arthritis |
| **Key Toxicities** | Stevens-Johnson syndrome, hepatitis, bone marrow depression, crystalluria |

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
