---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 199
---

# INfectious Mononucleosis

**Infectious mononucleosis** (often referred to as **glandular fever**) is a common, acute viral illness primarily affecting children, teenagers, and young adults. It is characterized by a classic triad of fever, tonsillopharyngitis, and lymphadenopathy, accompanied by profound fatigue.

#### Etiology and Transmission
*   **Causative Agent:** The primary pathogen is the **[[Epstein-Barr virus]]** (EBV), which is a member of the herpesvirus family. 
*   **Mode of Transmission:** The infection is highly contagious and is predominantly transmitted via **oral secretions** and saliva, leading to its colloquial designation as the "kissing disease".
*   **Incubation Period:** The incubation period is relatively long, typically lasting about 6 weeks.

#### Clinical Features
The clinical presentation of infectious mononucleosis can be severely unpleasant in the acute stage, but most children make a prompt recovery. The disease course often begins with non-specific flu-like symptoms and evolves into a distinct clinical picture:
*   **General Symptoms:** **High fever**, profound **fatigue**, and general **malaise**.
*   **Oropharyngeal Signs:** Patients frequently develop a terrible **sore throat** accompanied by **[[dysphagia]]** (difficulty swallowing) and **odynophagia** (painful swallowing). Examination typically reveals enlarged tonsils covered with a thick white exudate, and characteristic **petechiae** on the palate (junction of hard and soft palate).
*   **Lymphadenopathy:** Enlargement of lymph nodes is a hallmark, presenting as massive **cervical lymphadenopathy** and **axillary lymphadenopathy**.
*   **Organomegaly:** **[[Spleenomegaly and Hypersplenism#Splenomegaly|Splenomegaly]]** (with a palpable spleen tip) and **[[Chronic Liver Disease|hepatomegaly]]** are commonly seen.
*   **Cutaneous & Ocular Signs:** A fine **maculopapular rash** occurs in about 10% of cases. Swelling around the eyes (periorbital edema) can be seen in approximately 20% of patients.
*   **Hepatic Involvement:** Subclinical **hepatitis** with derangement of **[[liver function tests]]** is usual, though overt **[[jaundice]]** is uncommon. 

> [!warning] Diagram Alert
> Illustration of a patient highlighting the classic signs of infectious mononucleosis including exudative tonsillitis, palatal petechiae, cervical lymphadenopathy, and splenomegaly

#### Differential Diagnosis
When evaluating a patient for infectious mononucleosis, the following conditions should be considered:
*   **[[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]]** (CMV) infection
*   **[[Toxoplasmosis]]**
*   **[[Streptococcal pharyngitis]]**
*   **[[Diphtheria]]**
*   **HIV seroconversion illness** (can cause a glandular fever-like presentation)
*   **Acute infectious lymphocytosis**

#### Investigations and Diagnosis
Diagnosis is predominantly clinical but is supported and confirmed through targeted laboratory testing:
*   **Complete blood count (CBC):** Reveals a marked **lymphocytosis** with the presence of more than 10% **atypical lymphocytes** on the peripheral blood smear. 
*   **Screening Tests:** The **Monospot test** and **Paul Bunnell test** are useful rapid screening tests for detecting heterophile antibodies. However, it is important to note that these tests may yield false-negative results in young children, particularly those under 3 years of age.
*   **Specific Serology:** Testing for paired antibody titers is definitive. The presence of **anti-VCA IgM antibody** (Viral Capsid Antigen) confirms an acute EBV infection.
*   **Biochemistry:** **Liver function tests** should be checked as they frequently show elevated hepatic transaminases due to subclinical hepatitis.

#### Complications
While usually self-limiting, the disease can lead to severe or life-threatening complications:
*   **Airway obstruction**: Massive **tonsillar hypertrophy** and soft tissue edema can partially or completely obstruct the airway, leading to noisy breathing and respiratory distress.
*   **[[Spleenic artery aneurysm, infarct and rupture#Splenic Rupture|Splenic rupture]]**: The enlarged spleen is highly susceptible to traumatic rupture.
*   **Neurological Complications:** Rarely, patients may develop **aseptic meningitis**.

| System | Potential Complications in Infectious Mononucleosis |
| :--- | :--- |
| **Respiratory** | Severe airway obstruction due to massive tonsillar enlargement. |
| **Gastrointestinal** | Subclinical hepatitis; risk of splenic rupture. |
| **Neurological** | Aseptic meningitis. |

#### Management and Treatment
There is no specific antiviral cure for infectious mononucleosis; management is entirely supportive and symptom-directed.

*   **Supportive Care:** Maintain adequate hydration, nutrition, and bed rest. Administer analgesics and antipyretics (e.g., paracetamol) for fever and throat pain.
*   **Airway Management:** In cases of severe respiratory difficulty, extreme dysphagia, or massive tonsillar hypertrophy causing obstruction, systemic corticosteroids (such as intravenous **methylprednisolone** or parenteral **[[dexamethasone]]**) are indicated to rapidly reduce lymphoid swelling. Rarely, a **[[tonsillectomy]]** or **tracheotomy** may be required if medical management fails.
*   **Activity Restriction:** Patients *must* be strictly advised to avoid contact sports and heavy lifting until the splenomegaly has completely resolved to mitigate the high risk of **splenic rupture**.
*   **Antibiotic Precautions:** The prescription of **[[ampicillin]]** or **[[amoxicillin]]** is strictly contraindicated. If given to a patient with infectious mononucleosis (often mistaken for a bacterial sore throat), it reliably triggers a severe, generalized, and intensely itchy **maculopapular rash**. 
*   **Analgesic Precautions:** **[[Aspirin#Aspirin|Aspirin]]** must be avoided in children under 12 years of age due to the risk of precipitating **Reye's syndrome** during a viral illness. 

> **Mnemonic for Infectious Mononucleosis: K-I-S-S**
> **K** - **K**issing disease (transmission via saliva)
> **I** - **I**mmunology (Diagnosed by Monospot / anti-VCA IgM, atypical lymphocytes)
> **S** - **S**plenomegaly & Sore throat (Exudative tonsillitis)
> **S** - **S**ports avoidance (to prevent splenic rupture)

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
