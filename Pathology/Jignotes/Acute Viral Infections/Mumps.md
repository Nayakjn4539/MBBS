---
status: pending
tags: []
subject: Pathology
topic: Acute Viral Infections
up: 262
---

# Mumps

### Etiopathogenesis and Viral Characteristics

Mumps is an acute systemic viral infection characterized by transient inflammation of the [[salivary glands]] and potential involvement of other visceral organs and the [[central nervous system]]. 

*   **Viral Family:** It is caused by the [[mumps virus]], an encapsulated, single-stranded RNA virus belonging to the Paramyxoviridae family.
*   **Surface Glycoproteins:** The virus possesses two key types of surface glycoproteins crucial for its virulence:
    1.  A glycoprotein with hemagglutinin and neuraminidase activities (facilitates viral attachment and release).
    2.  A glycoprotein with cell fusion and cytolytic activities (promotes viral entry and formation of multinucleated cells).

### Transmission and Viral Dissemination

> [!warning] Diagram Alert
> Flowchart showing the transmission, replication, and systemic dissemination of the mumps virus from the respiratory tract to target organs

1.  **Entry:** The virus is transmitted primarily through inhalation of, or direct contact with, respiratory droplets.
2.  **Initial Replication:** The virus initially infects and multiplies within the upper respiratory epithelium.
3.  **Lymphatic Spread:** It drains to local [[lymph nodes]], where it replicates predominantly within [[lymphocytes]] (having a specific predilection for activated [[T cells]]).
4.  **Viremia & Dissemination:** Following replication, the virus enters the bloodstream causing transient viremia and systematically spreads to multiple glands and organs, most notably the salivary glands, testis, ovary, [[pancreas]], and central nervous system.
5.  **Target Tissue Injury:** In the salivary glands, the virus directly infects the ductal epithelial cells, resulting in cellular desquamation, local [[edema]], and intense [[inflammation]] responsible for the classic pain and glandular swelling.

### Clinical Features and Organ Involvement

> **Mnemonic for Mumps Complications:** **POP ME**
> *   **P**arotitis (Bilateral in 70% of cases)
> *   **O**rchitis / **O**ophoritis
> *   **P**ancreatitis
> *   **M**eningitis (Aseptic)
> *   **E**ncephalitis

*   **Mumps Parotitis:** The most common presentation, involving acute, doughy swelling and pain of the parotid glands. 
*   **Aseptic Meningitis:** This is the most common extra-salivary gland complication, occurring in up to 15% of cases. 
*   **[[Orchitis#Mumps Orchitis|Mumps Orchitis]]:** Often presents with severe testicular swelling. Because the testis is tightly bound by the tunica albuginea, the severe parenchymal swelling and edema can compromise local blood supply, leading to [[infarction]], subsequent scarring, [[testicular atrophy]], and potentially sterility.
*   **Mumps Pancreatitis:** Infection and destruction of the pancreatic acinar cells leads to the release of destructive digestive enzymes, presenting clinically as acute abdominal pain.

### Histopathology and Morphology

The morphological changes in mumps vary depending on the affected organ system, typically characterized by prominent mononuclear infiltrates and interstitial edema.

| Organ/Condition | Gross Morphology | Microscopic Features |
| :--- | :--- | :--- |
| **Parotitis** | Enlarged, doughy consistency. Cut surface is moist, glistening, and reddish-brown. | Interstitium shows marked edema and diffuse infiltration by [[macrophages]], lymphocytes, and plasma cells. Compression of acini and ducts is noted. Lumen of ducts may contain [[Leukocyte Classification#Neutrophils\|neutrophils]] and necrotic debris leading to focal epithelial damage. |
| **[[Orchitis]]** | Markedly swollen testes with focal hemorrhages. | Extensive interstitial edema and dense mononuclear cell infiltration. May show areas of infarction due to vascular compromise, followed by fibrotic scarring. |
| **[[Acute Pancreatitis\|Pancreatitis]]** | Swollen, hyperemic pancreas with scattered areas of fat necrosis. | Exhibits parenchymal necrosis and fat necrosis accompanied by a conspicuous neutrophil-rich inflammation. |
| **[[Arboviral Encephalitis\|Encephalitis]]** | Brain swelling and congestion. | Brain parenchyma demonstrates perivenous demyelination and distinct perivascular mononuclear cuffing. |

### Laboratory Diagnosis

*   **Clinical Diagnosis:** Most cases in endemic settings or outbreaks are readily diagnosed based on the classic clinical presentation of bilateral parotid swelling.
*   **Serology:** Detection of specific anti-mumps IgM antibodies confirms recent infection.
*   **Molecular Detection:** The detection of viral RNA via PCR from saliva or [[cerebrospinal fluid]] (in cases of meningitis/encephalitis) provides a definitive diagnosis.

### Prevention

*   **Vaccination:** Widespread implementation of the live-attenuated mumps vaccine (part of the MMR vaccine) has decreased the annual incidence by more than 99% compared to the pre-vaccine era. Occasional outbreaks are still noted in dense population settings (e.g., university campuses).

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
