---
status: Done
tags: []
subject: Forensic Medicine
topic: Legal Procedures
up: 7
---
# Perjury and IPC 193

**Perjury** is the act of willfully giving false evidence or fabricating false evidence by a witness while under oath or solemn affirmation in a judicial proceeding. In the context of Forensic Medicine, this applies to medical officers giving testimony or issuing certificates.

#### Definition
Perjury is defined as the **willful utterance of falsehood** by a witness who is bound by an oath or by an express provision of law to state the truth, or being bound by law to make a declaration upon any subject, makes any statement which is false, and which he either knows or believes to be false or does not believe to be true.

#### Legal Sections Involved

| **Section** | BNS | **Description**                                                                                                                                             |
| :----------- | :------ | :---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **IPC 191** | **BNS - 227** | Defines **"Giving False Evidence"**. It applies when a person legally bound by oath to state the truth makes a false statement.                             |
| **IPC 192** | **BNS - 228** | Defines **"Fabricating False Evidence"**. Creating false circumstances or entries to mislead a public servant or court.                                     |
| **IPC 193** | **BNS - 229** | Prescribes the **Punishment** for giving or fabricating false evidence.                                                                                     |
| **IPC 197** | **BNS - 233** | Issuing or signing a **false medical certificate**. This is considered equivalent to giving false evidence and is punishable in the same manner as IPC 193. |

#### Punishment under IPC 193
The severity of punishment depends on the nature of the proceeding where the false evidence is given.

1.  **Judicial Proceedings:**
    *   If false evidence is given during a stage of a judicial proceeding (e.g., in a Court trial).
    *   **Punishment:** Imprisonment of either description for a term which may extend to **7 years** + Fine.
2.  **Other Cases:**
    *   If false evidence is given in any other case (e.g., police investigation or administrative enquiry).
    *   **Punishment:** Imprisonment of either description for a term which may extend to **3 years** + Fine.

#### Medicolegal Aspects for Doctors
A doctor can be charged with perjury in the following scenarios:
*   **False Testimony:** Lying in the witness box regarding autopsy findings, injury reports, or clinical conditions to favor a particular party (Prosecution or Defense).
*   **False Certificates:** Issuing a false certificate regarding ill-health, age, death, or insanity (IPC 197). If a doctor certifies a healthy person as sick to help them evade duty or court appearance, they are liable under IPC 193.
*   **Changing Statements:** If a doctor makes two contradictory statements on oath (e.g., one during the committal proceedings and a contradictory one during the sessions trial), they can be prosecuted for perjury.

#### Hostile Witness and Perjury
*   A **Hostile Witness** is one who suppresses the truth or gives evidence against the party that called them.
*   While a hostile witness is cross-examined by their own lawyer to elicit the truth, if it is proven that they willfully lied under oath, they are liable for perjury under IPC 193.

---
### Mnemonic
**"One Nine Three, Set them FREE or give them SEVEN"**
*   **IPC 193**: Punishment for Perjury.
*   If you lie in Court (Judicial) -> **SEVEN** years jail.
*   If you lie elsewhere -> **THREE** years jail.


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
