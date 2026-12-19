---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 1004
---

# Inflammatory Myopathies

### Classification of Inflammatory Myopathies
Inflammatory myopathies represent a group of muscle diseases characterized by inflammation and injury of the skeletal muscles. These conditions can be broadly divided into autoimmune (idiopathic) and infective etiologies. 
*   **Autoimmune Myopathies**: Principally include [[Polymyositis]] and [[Dermatomyositis]].
*   **Infective Myopathies**: Include various forms of infective myositis resulting from direct microbial or parasitic invasion.

> [!warning] Diagram Alert
> Flowchart classifying inflammatory myopathies into autoimmune (Polymyositis, Dermatomyositis) and infective (Viral, Bacterial, Parasitic) categories

### Autoimmune Inflammatory Myopathies
Polymyositis and Dermatomyositis are the primary autoimmune conditions directly affecting the skeletal muscles. These systemic disorders are strongly associated with the presence of highly specific autoantibodies in the serum, which are critical for diagnosis. 

#### Diagnostic Biomarkers and Autoantibodies
Detection of Myositis-specific antibodies is a laboratory cornerstone in evaluating these conditions. Furthermore, generic autoimmune markers like Antinuclear antibodies (ANA) can also be positive in both Dermatomyositis and Polymyositis.

| Autoantibody | Target Antigen / Description |
| :--- | :--- |
| **Anti-Jo-1 antibody** | Directed against t-RNA histidyl synthetase. |
| **Anti-SRP antibody** | Directed against the signal recognition protein. |
| **Anti-Mi-2 antibody** | A highly specific marker for Polymyositis and Dermatomyositis. |
| **Antinuclear antibodies** | Non-specific markers frequently seen in [[Dermatological Signs#Connective Tissue Diseases\|connective tissue diseases]] including myositis. |

> **Mnemonic:** To easily recall the specific autoantibodies for inflammatory myopathies, remember "**Jo** **S**ees **M**uscles":
> *   **Jo**: Anti-Jo-1 antibody
> *   **S**: Anti-SRP antibody
> *   **M**: Anti-Mi-2 antibody

### Infective Myositis
Beyond autoimmune causes, skeletal muscles can be damaged by various infectious agents, leading to distinct forms of infective myositis.
*   **Viral Infections**: Can cause acute diffuse viral myositis.
*   **Bacterial Infections**: Can lead to localized pyogenic myositis (abscess formation) or severe, life-threatening necrotizing infections such as [[Clostridium Perfringens#Gas Gangrene|gas gangrene]].
*   **Parasitic Involvements**: Parasites can encyst within or directly invade muscle tissue, with a classic example being [[Cysticercosis]].

### Paraneoplastic Associations
Inflammatory myopathies can sometimes manifest secondary to an underlying malignancy. 
*   A polymyopathy closely resembling Polymyositis can present clinically as a neuromyopathic paraneoplastic syndrome.
*   *Pathogenesis*: This syndrome is poorly understood but is believed to result from an immunologic attack on normal muscle tissues. The initiating event is often the ectopic expression of antigens by tumor cells—antigens that are normally restricted entirely to the neuromuscular system. The host's immune system recognizes these ectopically expressed antigens as foreign and mounts a response (often taking the form of T-cell responses or cross-reacting antibodies) that leads to severe tissue damage in the muscles.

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
