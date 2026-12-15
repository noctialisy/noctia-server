import os, sys, subprocess, json, shutil

# Def Main
def main():
    commands = sys.argv

    if len(commands) <= 1:
        print('No command specified.')
        print('')

    else:
        with open('./settings.json') as settings_file:
            settings = json.load(settings_file)
            target = settings['target']

            for command in commands:
                if "build" in command:
                    if "wsl" in command:
                        settings['target'] = "wsl"
                        target = settings['target']
                        settings['target_deploy_path'] = settings['target_deploy_path_wsl']

                    if "local" in command:
                        settings['target'] = "local"
                        target = settings['target']
                        settings['target_deploy_path'] = settings['target_deploy_path_local']

                    if "protected" in command:
                        settings['target'] = "protected"
                        target = settings['target']
                        settings['target_deploy_path'] = settings['target_deploy_path_protected']
                    
                    # Replaces <ip_prefix>
                    for setting in settings:
                        if "_ip" in setting:
                            settings[setting] = str(settings[setting]).replace("<ip_prefix>", settings['ip_prefix'])

                    # Import settings from settings.json
                    src = './k8s_files/'
                    trg = './k8s_deploys/'
                    
                    files = os.listdir(src)

                    # Attempts to create the deployment folder
                    try: 
                        os.mkdir(trg)

                    except OSError as error:
                        if "already exists" not in str(error):
                            print(error)

                    # Make a copy of all files and handle changes
                    for fname in files:
                        filedata = ""

                        # Exclude components
                        if settings["ldap_enable"] == False and "ldap" in fname:
                            continue
                        if settings["apache_enable"] == False and "apache" in fname:
                            continue
                        if settings["mariadb_enable"] == False and "mariadb" in fname:
                            continue
                        if settings["wiki_enable"] == False and "wiki" in fname:
                            continue
                        if settings["shlink_enable"] == False and "shlink" in fname:
                            continue
                        if settings["owncast_enable"] == False and "owncast" in fname:
                            continue
                        if settings["jellyfin_enable"] == False and "jellyfin" in fname:
                            continue
                        if settings["postgres_enable"] == False and "postgres" in fname:
                            continue
                        if settings["keycloak_enable"] == False and "keycloak" in fname:
                            continue
                        if settings["seafile_enable"] == False and "seafile" in fname:
                            continue
                        if settings["netbird_enable"] == False and "netbird" in fname:
                            continue
                        if settings["memcached_enable"] == False and "memcached" in fname:
                            continue
                        if settings["searxng_enable"] == False and "searxng" in fname:
                            continue
                        if settings["qdrant_enable"] == False and "qdrant" in fname:
                            continue
                        if settings["n8n_enable"] == False and "n8n" in fname:
                            continue
                        if settings["openwebui_enable"] == False and "openwebui" in fname:
                            continue
                        if settings["kokoro_enable"] == False and "kokoro" in fname:
                            continue
                        if settings["n8n_enable"] == False and "n8n" in fname:
                            continue
                        if settings["qdrant_enable"] == False and "qdrant" in fname:
                            continue
                        if settings["unsloth_enable"] == False and "unsloth" in fname:
                            continue

                        # Make a first copy of the original file
                        shutil.copy2(os.path.join(src,fname), os.path.join(trg,fname))

                        # Open the target file
                        with open(os.path.join(trg,fname), 'r', encoding="utf-8") as file:
                            filedata = file.read()

                            for key in settings.keys():
                                filedata = filedata.replace('${' + key + '}', str(settings[key]))

                        # Write changes to file
                        with open(os.path.join(trg,fname), 'w', encoding="utf-8") as file:
                            file.write(filedata)

main()