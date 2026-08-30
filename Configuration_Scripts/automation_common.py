"""Shared Netmiko execution helper."""
from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoTimeoutException, NetmikoAuthenticationException


def execute(name, details, commands, mode, save=False):
    connection = None

    try:
        print(f"\nConnecting to {name} at {details['host']}:{details['port']}...")

        connection = ConnectHandler(
            **details,
            conn_timeout=30,
            auth_timeout=30,
            banner_timeout=30
        )

        # Do NOT use find_prompt() here.
        # Some GNS3 IOS switches can hang while Netmiko clears the buffer.

        if details.get("secret"):
            connection.enable()

        # Disable Cisco paging
        connection.write_channel("terminal length 0\n")

        # Give the switch a moment to respond
        import time
        time.sleep(1)

        # Clear any old output
        connection.read_channel()

        if mode == "config":

            output = connection.send_config_set(
                commands,
                read_timeout=60
            )

            print(output)

            if save:
                connection.save_config()

            print(f"\n{name} configuration completed successfully.")

        else:

            for command in commands:

                print(f"\n--- {name}: {command} ---")

                timeout = 120 if command.lower().startswith("traceroute") else 60

                output = connection.send_command(
                    command,
                    expect_string=r"[>#]",
                    read_timeout=timeout,
                    cmd_verify=False,
                    strip_prompt=False,
                    strip_command=False
                )

                print(output)

            print(f"\n{name} {mode} completed successfully.")

    except NetmikoTimeoutException as error:
        print(f"{name}: Connection timed out: {error}")

    except NetmikoAuthenticationException as error:
        print(f"{name}: Authentication failed: {error}")

    except Exception as error:
        print(f"{name}: Unexpected error: {error}")

    finally:
        if connection is not None:
            connection.disconnect()