[Русский](#russian) · [English](#english)

<a name="russian"></a>

# Политика конфиденциальности Akki (RU)

Редакция 1.2

Akki («Акки») — независимое приложение для Discord, предназначенное для управления сообществами и взаимодействия их участников. Настоящая политика объясняет, какие данные обрабатываются при использовании Акки, зачем они нужны и как пользователь может распоряжаться своими данными.

## 1. Область действия

Политика распространяется на работу Акки на серверах Discord, включая взаимодействие с ботом и обработку событий в пределах предоставленных ему разрешений. Некоторые события обрабатываются даже без вызова команды пользователем. Набор обрабатываемых данных зависит от включённых модулей. Политика также распространяется на встроенную игру Rabbit Party.

Discord отдельно обрабатывает данные в соответствии со своей [политикой конфиденциальности](https://discord.com/privacy).

## 2. Какие данные обрабатываются

- Идентификаторы Discord: пользователей, серверов, каналов, ролей и сообщений; доступные имена, никнеймы и данные публичного профиля, необходимые для отображения участников и работы разрешений.
- Настройки сервера, права доступа, состав команды, назначения и изменения ролей, действия администраторов.
- Статистика активности: количество сообщений и взаимодействий, время подключения к голосовым каналам, продолжительность использования камеры и трансляций, отметки времени. Акки не записывает звук, разговоры, видео или содержимое экрана.
- Данные прогресса: опыт, уровни, награды, балансы виртуальных монет, история переводов и административных изменений, а при подключении соответствующих функций — профили, достижения, инвентари, личные комнаты, пары, кланы и участие в событиях.
- Данные модерации: предупреждения, ограничения, изоляция (Jail), сроки, основания, история действий и апелляции.
- Данные обращений (тикетов): сведения, указанные в форме, сообщения в закрытом чате и добровольно приложенные материалы, включая изображения, могут обрабатываться при рассмотрении обращения.
- Данные Rabbit Party: при авторизации через Discord игра получает идентификатор пользователя и отображаемое имя (область доступа `identify`). Для сетевой игры обрабатываются временный идентификатор сеанса, идентификатор игровой комнаты, игровые действия, результаты, очки, отметки времени и технические данные соединения, необходимые для ограничения частоты запросов. Другие игроки видят отображаемые имена и результаты в общей игровой комнате. С добровольного согласия Rabbit Party передаёт Discord режим игры, счёт, время игры и число участников для отображения активности. Эту функцию можно отключить в игре; отказ не ограничивает доступ к ней.
- Служебные данные: вызовы команд, время событий, состояния модулей, ошибки и сведения, необходимые для диагностики и безопасности.

Sentinel фиксирует события изменения и удаления сообщений в каналах, для которых включено журналирование. При удалении в журнале отображается исходный текст сообщения, при изменении — текст до и после правки. Запись также может содержать идентификатор сообщения, автора, канал, время события и ссылку на сообщение. Для восстановления исходного текста Акки временно сохраняет содержимое сообщений. Доступ к журналам предоставляется только уполномоченным лицам для целей модерации. Sentinel не предназначен для создания бессрочного архива переписки и не собирает личные сообщения между пользователями. Исходные данные хранятся не дольше, чем это необходимо для работы журналирования; записи о нарушениях хранятся в соответствии с их целями модерации и правилами удаления данных. Материалы, которые пользователь сам передал в тикете, обрабатываются отдельно.

Акки не просит вводить пароли, личные токены аккаунтов Discord, банковские реквизиты или документы, удостоверяющие личность. Rabbit Party использует официальный процесс OAuth2 Discord: токен доступа, выданный Discord, применяется для подтверждения личности и авторизации в игре; он не записывается в журналы или постоянное хранилище.

## 3. Цели и основания обработки

Данные используются для предоставления функций Акки, исполнения команд, ведения статистики и виртуальной экономики, настройки сервера, модерации, рассмотрения обращений, предотвращения злоупотреблений, диагностики, восстановления после сбоев и выполнения законных обязанностей.

В зависимости от обстоятельств и применимого законодательства основанием обработки может быть предоставление запрошенной функции, законный интерес в обеспечении безопасности и работы сообщества, выполнение установленной законом обязанности либо согласие, когда оно необходимо. Согласие можно отозвать через поддержку. Отзыв не затрагивает законность ранее выполненной обработки.

Данные не продаются и не используются для таргетированной рекламы, оценки кредитоспособности, слежки или составления коммерческих профилей пользователей.

## 4. Кто может видеть данные

- Участники сервера могут видеть сведения, которые соответствующая функция делает доступными: например, рейтинг, уровень, статистику или публичную карточку участника.
- Владелец сервера и лица с назначенными правами могут видеть относящиеся к их обязанностям настройки, журналы, обращения и записи о модерации.
- Для модерации и доставки журналов может использоваться настроенный владельцем служебный канал, в том числе на другом подконтрольном ему сервере. Такой канал должен быть закрыт для посторонних; передача данных допускается только в пределах разрешений Discord и применимого законодательства.
- Разработчик Akki и уполномоченные поставщики инфраструктуры получают доступ лишь в объёме, необходимом для работы, поддержки и безопасности приложения. Discord получает сведения, необходимые для исполнения команд и доставки сообщений. Данные также могут предоставляться по законному требованию компетентного органа.

Инфраструктура Akki размещается у Timeweb Cloud, в Нидерландах. Доступ и трансграничная обработка данных осуществляются при соблюдении применимых требований. Настройки видимости и права участников на самом сервере контролирует его администрация.

## 5. Хранение и удаление

Данные сохраняются только на срок, необходимый для соответствующей цели обработки, обеспечения безопасности и исполнения законных обязанностей.

Сетевые сеансы Rabbit Party хранятся в оперативной памяти не более часа, игровые комнаты и их результаты удаляются после двух часов бездействия или перезапуска игрового сервиса. Эти данные не записываются в базу бота. Личные рекорды одиночных игр могут сохраняться локально в браузере и удаляются при очистке данных сайта. Доступ приложению можно отозвать в настройках Discord в разделе «Авторизованные приложения».

После выхода участника с сервера базовые записи его статистики, опыта и баланса подлежат очистке по истечении 30 суток. Это не означает автоматического уничтожения всех записей: материалы обращений, записи о наказаниях, операциях и служебном аудите имеют отдельные цели хранения. Агрегированные или обезличенные данные могут сохраняться без привязки к пользователю.

Материалы завершённых тикетов и другие записи, размещённые Акки в Discord, могут оставаться в каналах сервера. Прекращение использования приложения или отключение модуля не удаляет такие сообщения автоматически. При удалении данных из рабочих систем остаточные копии могут существовать до окончания установленного цикла резервирования; они не должны использоваться для восстановления удалённых данных без законного основания.

Запрос на удаление рассматривается независимо от автоматического срока очистки. Удаление выполняется без неоправданной задержки, кроме случаев обязательного хранения по закону. Если приложение прекращает работу или данные больше не нужны для разрешённых функций Discord, они подлежат удалению.

## 6. Защита данных

Akki использует ограничение доступа и разделение полномочий, резервирование и меры защиты инфраструктуры. Доступ к данным, необходимым для восстановления, предоставляется только уполномоченному разработчику. В случае инцидента принимаются меры по устранению его последствий и уведомлению Discord и затронутых пользователей в предусмотренных правилами и законом случаях.

Ни один способ хранения или передачи данных не обеспечивает абсолютной безопасности. Если вы обнаружили уязвимость или подозреваете неправомерный доступ, сообщите об этом через поддержку, не раскрывая сведения публично.

## 7. Ваши права

В пределах, предусмотренных применимым законодательством, пользователь может запросить сведения о себе, доступ к данным, исправление, удаление, ограничение обработки, возражение или получение копии данных в переносимом формате, а также обратиться к компетентному органу по защите персональных данных.

Чтобы направить запрос, обратитесь в [официальный сервер поддержки ︿ ATRIUM](https://discord.gg/ZSUpv25GRz) в закрытом обращении к разработчику. Укажите свой Discord ID, при необходимости ID сервера и суть запроса. Для защиты от удаления чужих данных может потребоваться подтверждение владения аккаунтом Discord; пароль или токен аккаунта не требуются.

Если сведения находятся в сообщениях или журналах Discord, запрос поможет определить, какие действия возможны со стороны Акки и какие требуют участия администрации сервера или Discord. Удаление прогресса и баланса может быть необратимым.

## 8. Возрастные ограничения

Акки предназначен для пользователей, которым разрешено пользоваться Discord в соответствии с его возрастными ограничениями и законодательством их страны. Приложение не предназначено для детей, не достигших минимального возраста Discord. Если обнаружится обработка данных такого пользователя, сообщите об этом через поддержку.

## 9. Изменения политики и связь

Актуальная редакция публикуется в официальном репозитории Akki Media. При существенном изменении целей или способов обработки пользователи информируются через доступные каналы; при необходимости запрашивается новое согласие.

Ответственный за работу приложения: разработчик Akki (cookiiekomori). Вопросы о конфиденциальности, данные и обращения: [︿ ATRIUM](https://discord.gg/ZSUpv25GRz).

[English](#english) · [Условия использования](TERMS.md#russian)

---

<a name="english"></a>

# Akki Privacy Policy (EN)

Version 1.2

Akki is an independent Discord application designed to help manage communities and support interaction among their members. This policy explains what data Akki processes, why it is needed, and how users can exercise their rights.

## 1. Scope

This policy covers Akki's operation on Discord servers, including interactions with the application and events processed within its granted permissions. Some events are processed even when a user does not invoke a command. The data processed depends on the enabled modules. This policy also covers the embedded Rabbit Party game.

Discord processes data separately under its own [Privacy Policy](https://discord.com/privacy).

## 2. Data we process

- Discord identifiers for users, servers, channels, roles and messages; available usernames, nicknames and public profile details needed to display members and manage permissions.
- Server settings, access permissions, staff membership, role assignments and changes, and administrative actions.
- Activity statistics: message and interaction counts, voice channel connection time, duration of camera and streaming activity, and timestamps. Akki does not record audio, conversations, video or screen content.
- Progress data: experience, levels, rewards, virtual coin balances, transfer history and administrative changes; where the respective features are enabled, profiles, achievements, inventories, private rooms, partnerships, clans and event participation.
- Moderation data: warnings, restrictions, isolation (Jail), durations, reasons, action history and appeals.
- Ticket data: information submitted through the form, messages in the private channel and voluntarily attached materials, including images, may be processed when handling a ticket.
- Rabbit Party data: when a user authorizes via Discord, the game obtains the user ID and display name (`identify` scope). Network play processes a temporary session identifier, game room identifier, game actions, results, scores, timestamps and connection data needed for rate limiting. Other players see display names and results in the shared game room. With your consent, Rabbit Party sends your game mode, score, play time and player count to Discord to display your activity. You can turn this feature off in the game; declining does not limit access to the game.
- Operational data: command use, event times, module states, errors and information necessary for troubleshooting and security.

Sentinel records message edits and deletions in channels configured for logging. A deletion log displays the original text, while an edit log displays the text before and after the edit. The record may also include the message identifier, author, channel, event time and message link. Akki temporarily retains message content to recover the original text. Logs are accessible only to authorized people for moderation purposes. Sentinel is not intended to create an indefinite conversation archive and does not collect private messages between users. Original data is retained no longer than necessary for logging; records relating to violations are retained according to their moderation purposes and data deletion rules. Materials a user voluntarily submits in a ticket are processed separately.

Akki does not ask users to enter Discord account passwords, personal account tokens, bank details or identity documents. Rabbit Party uses Discord's official OAuth2 flow: an access token issued by Discord is used to verify identity and authenticate the game, and is not written to logs or persistent storage.

## 3. Purposes and legal bases

Data is used to deliver Akki's features, execute commands, maintain statistics and the virtual economy, configure servers, support moderation, review requests, prevent abuse, diagnose issues, recover from failures and meet legal obligations.

Depending on the circumstances and applicable law, processing may be based on providing a requested service, legitimate interests in community safety and operations, compliance with a legal obligation, or consent when required. Consent can be withdrawn through support; withdrawal does not affect the lawfulness of processing before withdrawal.

Data is not sold or used for targeted advertising, credit scoring, surveillance or commercial user profiling.

## 4. Who can see data

- Server members may see information a feature makes available, such as a ranking, level, statistics or a public member card.
- The server owner and people granted appropriate permissions may see settings, logs, tickets and moderation records relevant to their duties.
- Moderation and log delivery may use a staff channel configured by the server owner, including a channel on another server under their control. Such channels must be restricted to authorized people; data sharing is permitted only within Discord's rules and applicable law.
- Akki's developer and authorized infrastructure providers have access only as needed for operation, support and security. Discord receives information required to execute commands and deliver messages. Data may also be disclosed in response to a lawful request by a competent authority.

Akki's infrastructure is hosted by Timeweb Cloud in the Netherlands. Access and cross-border processing are subject to applicable requirements. Visibility settings and member permissions on Discord servers are controlled by their administrators.

## 5. Retention and deletion

Data is retained only as long as needed for its processing purpose, security and compliance with legal obligations.

Rabbit Party network sessions are retained in memory for no more than one hour. Game rooms and their results are removed after two hours of inactivity or a restart of the game service. These data are not written to the bot database. Personal offline game records may be stored locally in the browser and can be removed by clearing site data. Application access can be revoked in Discord's Authorized Apps settings.

After a member leaves a server, basic records of their statistics, experience and balance are scheduled for deletion after 30 days. This does not mean all records are automatically erased: tickets, punishments, transactions and administrative audit records have separate retention purposes. Aggregated or anonymized information may be retained without identifying a user.

Materials from closed tickets and other records that Akki posts on Discord may remain in server channels. Disabling a module or ceasing use of the application does not automatically delete those messages. After deletion from live systems, residual copies may remain until the established backup rotation ends; such copies must not be used to restore deleted data without a lawful basis.

Deletion requests are considered independently of automatic expiry. Data is deleted without undue delay unless retention is required by law. Data must also be deleted if the application ceases operation or the data is no longer needed for permitted Discord functionality.

## 6. Data security

Akki uses access restrictions, separation of permissions, backups and infrastructure safeguards. Access to data needed for recovery is limited to the authorized developer. In the event of a security incident, steps are taken to address its impact and notify Discord and affected users where required by applicable rules and law.

No storage or transmission method is absolutely secure. If you discover a vulnerability or suspect unauthorized access, contact support rather than disclosing relevant details publicly.

## 7. Your rights

Where applicable law provides these rights, users may request information about their data, access, correction, erasure, restriction, objection or a portable copy of their data and may contact the competent data protection authority.

To submit a request, contact the developer privately through the [official ︿ ATRIUM support server](https://discord.gg/ZSUpv25GRz). Include your Discord ID, the server ID if relevant, and the nature of your request. Proof that you control the Discord account may be needed to protect others' data; your account password or token is never required.

For information in Discord messages or logs, support can determine which steps Akki can take and which require action by the server administrators or Discord. Deleting progress and balances may be irreversible.

## 8. Age requirements

Akki is intended for users who meet Discord's age requirements and applicable laws in their country. It is not intended for children below Discord's minimum age. If you discover that such a user's data has been processed, contact support.

## 9. Policy changes and contact

The current version is published in the official Akki Media repository. Users will be informed of material changes to processing purposes or methods through available channels; fresh consent will be requested where necessary.

Responsible for the application: Akki's developer (cookiiekomori). Privacy inquiries, data requests and support: [︿ ATRIUM](https://discord.gg/ZSUpv25GRz).

[Русский](#russian) · [Terms of Service](TERMS.md#english)
