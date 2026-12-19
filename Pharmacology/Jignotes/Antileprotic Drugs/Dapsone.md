---
status: pending
tags: []
subject: Pharmacology
topic: Antileprotic Drugs
up: 1050
---

# Dapsone

Dapsone is a broad-spectrum sulfone and the principal antileprotic drug used in the treatment of [[leprosy]] (Hansen's disease). Due to its antimicrobial and anti-inflammatory properties, it serves multiple roles in both infectious diseases and dermatological conditions.

### Mechanism of Action
*   **Target Enzyme:** Dapsone acts as a structural analogue of para-aminobenzoic acid (PABA). 
*   **Enzymatic Inhibition:** It is a competitive inhibitor of the enzyme dihydropteroate synthase (encoded by the *folP1* gene). 
*   **Outcome:** It disrupts folate synthesis, which is essential for bacterial nucleotide production, exerting a **bacteriostatic** effect against [[Mycobacterium leprae]].

> [!warning] Diagram Alert
> Flowchart illustrating the folate synthesis pathway showing Dapsone competitively inhibiting dihydropteroate synthase and blocking the conversion of PABA to dihydrofolic acid

### Pharmacokinetics (ADME)

| Parameter | Description |
| :--- | :--- |
| **Absorption** | Complete oral absorption. |
| **Distribution** | Penetrates widely into tissues. It is retained in the skin, muscle, liver, and kidneys for up to 3 weeks. Readily enters the [[cerebrospinal fluid]] (CSF) and epithelial lining fluid. |
| **Metabolism** | Undergoes hepatic metabolism via two major pathways:<br>1. **N-acetylation:** Catalyzed by N-acetyltransferase type 2 (NAT2). Patients exhibit genetic polymorphism (fast vs. slow acetylators).<br>2. **N-oxidation:** Catalyzed by CYP2E1 and CYP2C to form dapsone hydroxylamine. This toxic metabolite enters red blood cells and promotes methemoglobin formation. |
| **Excretion** | Predominantly excreted in the urine (70-80%) as acid-labile mono-N-glucuronide and mono-N-sulfamate conjugates. Undergoes [[Excretion of Drugs#Enterohepatic Recirculation\|enterohepatic recirculation]], contributing to long-term blood retention. |
| **Half-life** | Long elimination half-life of 20 to 30 hours. Periodic interruption of treatment is advisable due to prolonged retention. |

### Mechanism of Resistance
Resistance occurs primarily via chromosomal mutations in genes encoding dihydropteroate synthase (e.g., *folP1* mutations).

### Clinical Indications

#### 1. Antimicrobial Uses
*   **Leprosy**: Used as a first-line agent in multidrug therapy (MDT) along with [[Rifampin]] and [[Clofazimine]].
*   **Pneumocystis jirovecii pneumonia**: Used for prophylaxis and treatment in immunocompromised patients (e.g., [[HIV  AIDS|HIV]]/[[AIDS]]).
*   **[[Toxoplasmosis]]**: Prophylaxis for [[Toxoplasma gondii]] infections.
*   *(Note: While historically utilized, it is no longer recommended for [[malaria]] treatment).*

#### 2. Anti-inflammatory & Dermatological Uses
Because of its inhibitory effects on neutrophil migration and local inflammatory cascades, it is highly effective for:
*   [[Dermatitis herpetiformis]] (associated with [[celiac disease]])
*   Pemphigoid
*   Linear IgA bullous disease
*   [[Relapsing polychondritis]]
*   Ulcers caused by the brown recluse spider

### Adverse Effects
Dapsone causes a high incidence of adverse drug reactions, mandating strict clinical monitoring:

| Category | Specific Adverse Effects |
| :--- | :--- |
| **Hematological** | **Hemolysis**: A predictable, dose-related oxidant stress that causes severe, life-threatening hemolysis in patients with **[[Glucose-6-Phosphate dehydrogenase Deficiency\|G6PD deficiency]]**. <br>**[[Methemoglobinemia\|Methemoglobinemia]]**: Caused by the hydroxylamine metabolite. |
| **Immunological** | **Dapsone syndrome**: A potentially fatal hypersensitivity reaction resembling [[infectious mononucleosis]] (presents with [[fever]], lymphadenopathy, and hepatitis). <br>**[[Leprosy\|Erythema nodosum leprosum]]**: Exacerbation of lepromatous lesions (lepra reactions). |
| **Gastrointestinal** | Anorexia, nausea, and vomiting. |
| **Neurological** | Peripheral neuropathy. |
| **Dermatological** | Allergic dermatitis, skin rashes. |

### Important Drug Interactions & Precautions
*   **G6PD testing** is mandatory prior to initiating Dapsone therapy to prevent severe hemolytic crises.
*   **Interaction with Clofazimine**: The anti-inflammatory properties of Clofazimine may be inhibited when co-administered with Dapsone.

### Easy Mnemonics 

**1. Drugs Metabolized by Acetylation (NAT2)**
*Remember:* **HIPS Dance**
*   **H** = Hydralazine
*   **I** = [[Isoniazid]]
*   **P** = [[Procainamide]]
*   **S** = [[Sulfonamides]]
*   **Da** = **Dapsone**

**2. Drugs causing severe hemolysis in G6PD deficiency**
*Remember:* **Dr. MANISH**
*   **D** = **Dapsone**
*   **M** = Methylene blue / Menadione (Vit K)
*   **A** = Antimalarials (e.g., [[Primaquine]])
*   **N** = [[Nitrofurantoin]] / Nalidixic acid
*   **I** = Isoniazid
*   **S** = Sulfonamides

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
