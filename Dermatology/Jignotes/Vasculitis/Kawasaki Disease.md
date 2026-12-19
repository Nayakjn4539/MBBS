---
status: pending
tags: []
subject: Dermatology
topic: Vasculitis
up: 178
---

# Kawasaki Disease

### Overview of Kawasaki Disease

Kawasaki disease, also known as mucocutaneous lymph node syndrome, is an acute, self-limited form of vasculitis. The typical presentation is an irritable, ill-appearing, febrile infant or child who is younger than 5 years old. 

### Diagnostic Criteria 

The American Heart Association has established strict diagnostic criteria for Kawasaki disease. A definitive diagnosis requires the presence of a [[fever]] lasting for 5 days or longer, combined with at least four of the five cardinal mucocutaneous features.

> **Mnemonic:** Remember **CRASH and Burn** to easily recall the diagnostic criteria!
> *   **C** - **C**onjunctivitis
> *   **R** - **R**ash
> *   **A** - **A**denopathy
> *   **S** - **S**trawberry tongue / **S**tomatitis
> *   **H** - **H**ands and feet edema
> *   **Burn** - **F**ever for $\ge$ 5 days

> [!warning] Diagram Alert
> A visual flowchart showing a crying, febrile child in the center with 5 branching arrows pointing to the clinical signs: red eyes, polymorphous body rash, enlarged neck node, red cracked lips/tongue, and swollen/peeling hands and feet

#### The 5 Cardinal Features
1. **Conjunctival injection**: Characteristically nonexudative.
2. **Skin eruption**: The rash is polymorphous and can present as macular, morbilliform, urticarial, scarlatiniform, erythema multiforme–like, pustular, or erythema marginatum–like.
3. **Cervical lymphadenitis**: Enlargement of the cervical lymph nodes.
4. **Stomatitis**: Manifests as an injected [[pharynx]], a strawberry tongue, and fissuring cheilitis.
5. **Extremity Changes**: Includes [[edema]] of the hands and feet.

### Distinctive Cutaneous and Clinical Findings

*   **Perianal Involvement**: A highly characteristic early finding (occurring within the first week) is an erythematous, desquamating perianal eruption, which is seen in about two-thirds of patients.
*   **Ocular/Facial Signs**: Periorbital edema is occasionally reported.
*   **Acral Desquamation**: As the disease progresses, classic desquamation (peeling) of the fingers and toes occurs.

### Pathogenesis and Laboratory Findings

*   **Genetics**: Susceptibility to Kawasaki disease and the subsequent formation of coronary artery aneurysms is associated with the ITPKC functional polymorphism. 
*   **Hematology**: Sequential changes in platelet counts are a key feature; patients often present with an initial [[Drug Induced Thrombocytopenia|thrombocytopenia]] which is then followed by a reactive thrombocytosis.

### Complications

Between 15% and 20% of children with Kawasaki disease are at risk for severe complications. The most feared and characteristic sequelae are cardiac lesions. Specifically, the vasculitis can lead to the development of coronary aneurysms. 

### Differential Diagnosis

Differentiating Kawasaki disease from other febrile childhood illnesses is critical, particularly in regions where tropical infections are endemic.

| Condition | Overlapping Features | Distinguishing Factors |
| :--- | :--- | :--- |
| **Kawasaki disease** | Persistent fever (>1 week), reactive thrombocytosis, macular rash. | Specific criteria including strawberry tongue, fissuring cheilitis, and cardiac lesions. |
| **[[Dengue fever]]** | Persistent fever, initial thrombocytopenia, identical clinical presentation. | Caused by a viral infection; both dengue fever and Kawasaki disease can actually occur simultaneously in children, making the clinical dilemma exceedingly difficult. |

### Treatment and Management

The goal of treatment is to reduce systemic [[inflammation]] and prevent coronary artery aneurysms. 

*   **First-Line Therapy**: [[Immunoglobulins|Intravenous immunoglobulin]] (IVIG) is the cornerstone of therapy and possesses significant therapeutic utility.
*   **Refractory Disease**: In patients who show resistance to initial intravenous immunoglobulin treatment, systemic [[Topical and Systemic Corticosteroids|corticosteroids]] such as [[prednisolone]] can be utilized.
*   **Biologic Agents**: For cases of refractory Kawasaki disease complicated by coronary aneurysms, the use of [[infliximab]] (a TNF-alpha inhibitor) has been an effective treatment strategy.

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
